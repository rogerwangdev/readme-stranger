"""Inject known README defects into eval/fixture and check the agent finds them.

    uv run --env-file .env python eval/run_eval.py [--model M] [--only NAME] [--jobs 4]

A broken case is caught if the verdict is not "works" and some error/warning finding has an
expected category (all of them, for "expect_all" cases). A clean case passes if the verdict is "works".
"""

import argparse
import json
import shutil
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from readme_stranger.agent import final_verdict
from readme_stranger.cli import check_repo

HERE = Path(__file__).parent


def make_case(case: dict) -> Path:
    root = Path(tempfile.mkdtemp(prefix=f"rs-eval-{case['name']}-")) / "csvsum"
    shutil.copytree(HERE / "fixture", root)
    for edit in case["edits"]:
        path = root / edit["file"]
        text = path.read_text(encoding="utf-8")
        assert text.count(edit["find"]) == 1, f"{case['name']}: edit target not found once in {edit['file']}"
        path.write_text(text.replace(edit["find"], edit["replace"]), encoding="utf-8", newline="\n")
    return root


def score(case: dict, result) -> tuple[bool, str, list]:
    verdict = final_verdict(result)
    found = sorted({f["category"] for f in result.findings if f["severity"] in ("error", "warning")})
    if not case["expect"]:
        return verdict == "works", verdict, found
    hits = [c for c in case["expect"] if c in found]
    ok = verdict != "works" and (len(hits) == len(case["expect"]) if case.get("expect_all") else bool(hits))
    return ok, verdict, found


def run_case(case, args):
    repo = make_case(case)
    try:
        result = check_repo(str(repo), args.image, args.model, args.max_steps,
                            HERE / "results" / case["name"], log=lambda *_: None)
    finally:
        shutil.rmtree(repo.parent, ignore_errors=True)
    ok, verdict, found = score(case, result)
    print(f"{'PASS' if ok else 'FAIL'}  {case['name']:<32} verdict={verdict:<16} found={found}", flush=True)
    return {"case": case["name"], "ok": ok, "verdict": verdict, "found": found,
            "expected": case["expect"], "commands": len(result.steps)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="gpt-5.4-mini")
    parser.add_argument("--image", default="python:3.12-bookworm")
    parser.add_argument("--max-steps", type=int, default=40)
    parser.add_argument("--only", action="append", help="run only this case (repeatable)")
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()

    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    if args.only:
        cases = [c for c in cases if c["name"] in args.only]
    with ThreadPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(lambda c: run_case(c, args), cases))

    clean = [r for r in rows if not r["expected"]]
    broken = [r for r in rows if r["expected"]]
    summary = {
        "model": args.model,
        "broken_caught": f"{sum(r['ok'] for r in broken)}/{len(broken)}",
        "clean_passed": f"{sum(r['ok'] for r in clean)}/{len(clean)}",
        "rows": rows,
    }
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"\nbroken README caught: {summary['broken_caught']}   clean README passed: {summary['clean_passed']}")


if __name__ == "__main__":
    main()
