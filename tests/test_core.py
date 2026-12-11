from pathlib import Path

from readme_stranger.agent import Result, Step, final_verdict
from readme_stranger.report import render
from readme_stranger.sandbox import find_readme, remove_tree, stage_target, truncate


def finding(severity="error", category="missing_dependency"):
    return {"severity": severity, "category": category, "readme_step": "Install",
            "problem": "requests is not in requirements.txt", "evidence": "ModuleNotFoundError",
            "suggested_fix": "add requests"}


def step(kind="readme", command="pip install -r requirements.txt"):
    return Step(command, kind, "Install", 0, 1.0)


def test_works_stays_works_when_clean():
    assert final_verdict(Result(verdict="works", steps=[step(), step("inspect", "ls")])) == "works"


def test_info_findings_do_not_downgrade():
    r = Result(verdict="works", findings=[finding("info", "needs_secret")], steps=[step()])
    assert final_verdict(r) == "works"


def test_workaround_downgrades_works_even_without_findings():
    r = Result(verdict="works", steps=[step(), step("workaround", "pip install requests")])
    assert final_verdict(r) == "works_with_gaps"


def test_error_finding_downgrades_works():
    assert final_verdict(Result(verdict="works", findings=[finding()])) == "works_with_gaps"


def test_broken_and_incomplete_pass_through():
    assert final_verdict(Result(verdict="broken")) == "broken"
    assert final_verdict(Result()) == "incomplete"


def test_report_lists_workarounds_and_findings():
    r = Result(verdict="works", summary="ok", model="m", findings=[finding()],
               steps=[step(), step("workaround", "pip install requests")])
    md = render(r, "some/repo")
    assert "works_with_gaps" in md
    assert "## Commands the README did not give" in md
    assert "`pip install requests`" in md
    assert "requests is not in requirements.txt" in md


def test_truncate_keeps_head_and_tail():
    text = "A" * 5000 + "B" * 5000
    out = truncate(text, 1000)
    assert out.startswith("A" * 500) and out.endswith("B" * 500) and "cut" in out


def test_stage_target_drops_secrets_and_venv(tmp_path: Path):
    src = tmp_path / "proj"
    (src / ".venv" / "lib").mkdir(parents=True)
    (src / "README.md").write_text("# hi")
    (src / ".env").write_text("OPENAI_API_KEY=sk-real")
    (src / ".env.example").write_text("OPENAI_API_KEY=")
    (src / "sub").mkdir()
    (src / "sub" / ".env.local").write_text("X=1")
    staged = stage_target(str(src))
    names = {p.relative_to(staged).as_posix() for p in staged.rglob("*")}
    assert "README.md" in names and ".env.example" in names
    assert ".env" not in names and "sub/.env.local" not in names
    assert not any(n.startswith(".venv") for n in names)
    assert find_readme(staged).name == "README.md"
    remove_tree(staged.parent)


def test_placeholder_detection():
    from readme_stranger.agent import looks_like_placeholder
    for cmd in ["python -m csvsum path/to/your-sales.csv", "tool <input-file>", "cat your_config.toml"]:
        assert looks_like_placeholder(cmd), cmd
    for cmd in ["pip install -r requirements.txt", "python -m csvsum data/sales.csv --json | jq '.total'",
                "echo a > /tmp/out.txt", "cd bookmark.py"]:
        assert not looks_like_placeholder(cmd), cmd


def test_remove_tree_deletes_read_only_files(tmp_path: Path):
    import os
    import stat
    from readme_stranger.sandbox import remove_tree
    target = tmp_path / "repo" / ".git" / "objects"
    target.mkdir(parents=True)
    f = target / "pack"
    f.write_text("x")
    os.chmod(f, stat.S_IREAD)
    remove_tree(tmp_path / "repo")
    assert not (tmp_path / "repo").exists()


def test_gaps_with_only_info_findings_is_works():
    r = Result(verdict="works_with_gaps", findings=[finding("info", "other")], steps=[step()])
    assert final_verdict(r) == "works"


def test_gaps_with_warning_stays_gaps():
    r = Result(verdict="works_with_gaps", findings=[finding("warning", "other")], steps=[step()])
    assert final_verdict(r) == "works_with_gaps"


def test_stage_target_keeps_git_for_local_repo(tmp_path: Path):
    import subprocess
    src = tmp_path / "proj"
    src.mkdir()
    (src / "README.md").write_text("# hi")
    subprocess.run(["git", "init", "-q", str(src)], check=True)
    staged = stage_target(str(src))
    assert (staged / ".git").is_dir() and (staged / "README.md").is_file()
    remove_tree(staged.parent)


class FakeClient:
    """Stands in for the OpenAI client: replays scripted `finish`/`run` calls."""

    def __init__(self, turns):
        from types import SimpleNamespace as NS
        import json

        self.inputs = []
        self._turns = [
            NS(usage=None, output=[
                NS(type="function_call", name=name, call_id=f"c{n}-{i}", arguments=json.dumps(args),
                   model_dump=lambda **_kw: {})
                for i, (name, args) in enumerate(turn)])
            for n, turn in enumerate(turns)]
        self.responses = NS(create=self._create)

    def _create(self, **kwargs):
        from types import SimpleNamespace as NS

        self.inputs.append(list(kwargs["input"]))
        if len(self.inputs) > len(self._turns):
            return NS(usage=None, output=[])
        return self._turns[len(self.inputs) - 1]


def finish_args(findings, verdict="works_with_gaps"):
    return {"verdict": verdict, "summary": "s", "findings": findings}


def run_fake(turns):
    from readme_stranger.agent import run_agent

    client = FakeClient(turns)
    result = run_agent(None, "README.md", "# hi", "img", "m", max_steps=len(turns), log=lambda _m: None, client=client)
    return result, client


def test_findings_are_reviewed_once_and_the_second_answer_wins():
    from readme_stranger.agent import REVIEW

    result, client = run_fake([[("finish", finish_args([finding("error")]))],
                               [("finish", finish_args([finding("info")]))]])
    assert [f["severity"] for f in result.findings] == ["info"]
    assert final_verdict(result) == "works"
    assert any(item.get("output") == REVIEW for item in client.inputs[1])


def test_review_is_asked_only_once():
    result, client = run_fake([[("finish", finish_args([finding("error")]))],
                               [("finish", finish_args([finding("warning")]))]])
    assert len(client.inputs) == 2 and result.findings[0]["severity"] == "warning"


def test_no_review_when_there_is_nothing_to_review():
    result, client = run_fake([[("finish", finish_args([finding("info")], "works"))]])
    assert len(client.inputs) == 1 and result.verdict == "works"


def test_first_findings_are_kept_if_the_review_never_finishes():
    result, _client = run_fake([[("finish", finish_args([finding("error")]))]])
    assert result.verdict == "works_with_gaps" and result.findings[0]["severity"] == "error"


def test_finish_on_the_last_turn_is_still_reviewed():
    from readme_stranger.agent import run_agent

    client = FakeClient([[("finish", finish_args([finding("error")]))],
                         [("finish", finish_args([]))]])
    result = run_agent(None, "README.md", "# hi", "img", "m", max_steps=1, log=lambda _m: None, client=client)
    assert result.findings == []
