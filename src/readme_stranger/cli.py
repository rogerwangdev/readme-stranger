import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

import openai

from . import __version__
from .agent import final_verdict, run_agent
from .report import render
from .sandbox import Sandbox, find_readme, remove_tree, stage_target

EXIT_CODES = {"works": 0, "works_with_gaps": 1, "broken": 1, "incomplete": 2}


def _fail(message: str) -> int:
    print(f"readme-stranger: {message}", file=sys.stderr)
    return 2


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="readme-stranger",
        description="Follow a repo's README in a fresh Docker container and report where a stranger gets stuck.",
    )
    parser.add_argument("target", help="git URL or local path of the repo to test")
    parser.add_argument("--image", default="python:3.12-bookworm", help="Docker image for the clean machine (default: %(default)s)")
    parser.add_argument("--model", default=os.getenv("READMESTRANGER_MODEL", "gpt-5.4-mini"), help="OpenAI model (default: %(default)s)")
    parser.add_argument("--max-steps", type=int, default=40, help="max model turns (default: %(default)s)")
    parser.add_argument("--out", default="readme-stranger-report", help="folder for report.md and trace.jsonl (default: %(default)s)")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)

    if not os.getenv("OPENAI_API_KEY"):
        return _fail("set OPENAI_API_KEY first (it stays on your machine; it is never passed into the container)")
    if not shutil.which("docker") or subprocess.run(["docker", "info"], capture_output=True).returncode != 0:
        return _fail("Docker is not available. Install Docker and make sure it is running (`docker info`).")

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        result = check_repo(args.target, args.image, args.model, args.max_steps, Path(args.out))
    except (subprocess.CalledProcessError, FileNotFoundError, LookupError, RuntimeError) as exc:
        return _fail(f"could not test {args.target}: {exc}")
    except openai.AuthenticationError:
        return _fail("OpenAI rejected the API key. Check OPENAI_API_KEY.")
    except openai.APIError as exc:
        return _fail(f"OpenAI API error, run stopped: {exc}")
    print()
    print((Path(args.out) / "report.md").read_text(encoding="utf-8"))
    print(f"Saved {Path(args.out) / 'report.md'} and {Path(args.out) / 'trace.jsonl'}")
    return EXIT_CODES[final_verdict(result)]


def check_repo(target: str, image: str, model: str, max_steps: int, out: Path, log=print):
    """Stage the repo, run the agent in a fresh container, write report.md and trace.jsonl."""
    repo = stage_target(target)
    try:
        readme_path = find_readme(repo)
        if readme_path is None:
            raise LookupError("no README found at the top of the repo")
        out.mkdir(parents=True, exist_ok=True)
        log(f"Testing {target} ({readme_path.name}) in {image} with {model}...")
        with Sandbox(image) as sandbox, open(out / "trace.jsonl", "w", encoding="utf-8") as trace:
            sandbox.start(repo)
            result = run_agent(
                sandbox, readme_path.name, readme_path.read_text(encoding="utf-8", errors="replace"),
                image=image, model=model, max_steps=max_steps, trace=trace, log=log,
            )
    finally:
        remove_tree(repo.parent)
    (out / "report.md").write_text(render(result, target), encoding="utf-8")
    return result


if __name__ == "__main__":
    sys.exit(main())
