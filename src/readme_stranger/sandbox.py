"""Run shell commands in a throwaway Docker container, like a stranger's terminal."""

import os
import shutil
import stat
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

MAX_OUTPUT = 6000
SKIP_NAMES = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache", ".mypy_cache"}

# Each `run` is a fresh `docker exec`, but a stranger's terminal keeps its
# directory, exported variables, aliases and shell functions between commands
# (cd, source .venv/bin/activate, export FOO=..., source ~/.bashrc). The wrapper
# restores and saves that state around each command.
WRAPPER = r"""
shopt -s expand_aliases
cd "$(cat /tmp/.rs_cwd 2>/dev/null || echo /work)"
[ -f /tmp/.rs_env ] && source /tmp/.rs_env
eval "$1"
rc=$?
pwd > /tmp/.rs_cwd
{ export -p | grep -v -E ' (PWD|OLDPWD|SHLVL)='; alias -p; declare -f; } > /tmp/.rs_env
exit $rc
"""


def truncate(text: str, limit: int = MAX_OUTPUT) -> str:
    if len(text) <= limit:
        return text
    half = limit // 2
    return f"{text[:half]}\n... [{len(text) - limit} chars cut] ...\n{text[-half:]}"


def _clear_readonly_and_retry(func, path, _exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def remove_tree(path: Path) -> None:
    """shutil.rmtree that also deletes read-only files (git objects on Windows)."""
    try:
        if sys.version_info >= (3, 12):
            shutil.rmtree(path, onexc=_clear_readonly_and_retry)
        else:
            shutil.rmtree(path, onerror=_clear_readonly_and_retry)
    except OSError:
        pass


def _is_secret_file(name: str) -> bool:
    return name == ".env" or (name.startswith(".env.") and name not in {".env.example", ".env.sample", ".env.template"})


def stage_target(target: str) -> Path:
    """Copy the target repo into a temp dir, without secrets or local build junk.

    A URL is shallow-cloned. A local git repo is copied as tracked + untracked,
    non-ignored files (so uncommitted README edits are tested, but gitignored
    build output a stranger would not have is left behind). A plain folder is
    copied minus virtualenvs and caches. .env files never leave the host.
    """
    dest = Path(tempfile.mkdtemp(prefix="readme-stranger-")) / "repo"
    if "://" in target or target.startswith("git@"):
        clone = subprocess.run(["git", "clone", "--depth", "1", "--quiet", target, str(dest)],
                               capture_output=True, text=True)
        if clone.returncode != 0:
            remove_tree(dest.parent)
            raise RuntimeError(f"git clone failed: {clone.stderr.strip() or 'unknown error'}")
        remove_tree(dest / ".git")
    else:
        src = Path(target).resolve()
        if not src.is_dir():
            remove_tree(dest.parent)
            raise FileNotFoundError(f"not a directory: {target}")
        listing = subprocess.run(
            ["git", "-C", str(src), "ls-files", "-co", "--exclude-standard", "-z"],
            capture_output=True, text=True,
        )
        if listing.returncode == 0 and (src / ".git").exists():
            for rel in filter(None, listing.stdout.split("\0")):
                if (src / rel).is_file():
                    (dest / rel).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src / rel, dest / rel)
            dest.mkdir(parents=True, exist_ok=True)
        else:
            shutil.copytree(src, dest, ignore=lambda _d, names: [n for n in names if n in SKIP_NAMES])
    for root, _dirs, files in os.walk(dest):
        for name in files:
            if _is_secret_file(name):
                os.remove(os.path.join(root, name))
    return dest


def find_readme(repo: Path) -> Path | None:
    for name in sorted(os.listdir(repo)):
        if name.lower() in {"readme.md", "readme.rst", "readme.txt", "readme", "readme.markdown"}:
            return repo / name
    return None


class Sandbox:
    def __init__(self, image: str):
        self.image = image
        self.name = f"readme-stranger-{uuid.uuid4().hex[:8]}"

    def start(self, repo: Path) -> None:
        started = subprocess.run(
            ["docker", "run", "-d", "--name", self.name, "-w", "/work", self.image, "sleep", "infinity"],
            capture_output=True, text=True,
        )
        if started.returncode != 0:
            raise RuntimeError(f"Docker could not start image {self.image!r}: {started.stderr.strip()}")
        if subprocess.run(["docker", "exec", self.name, "bash", "-c", "true"], capture_output=True).returncode != 0:
            raise RuntimeError(f"image {self.image!r} has no bash; pick an image that does (e.g. a Debian/Ubuntu based one)")
        subprocess.run(["docker", "cp", f"{repo}{os.sep}.", f"{self.name}:/work"], check=True, capture_output=True)

    def run(self, command: str, timeout: int = 120) -> tuple[int, str]:
        try:
            proc = subprocess.run(
                ["docker", "exec", self.name, "bash", "-lc", WRAPPER, "bash", command],
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout,
            )
        except subprocess.TimeoutExpired as exc:
            out = (exc.stdout or "") if isinstance(exc.stdout, str) else (exc.stdout or b"").decode(errors="replace")
            return 124, truncate(out + f"\n[timed out after {timeout}s; if this starts a server, run it in the background]")
        return proc.returncode, truncate(proc.stdout + proc.stderr)

    def stop(self) -> None:
        subprocess.run(["docker", "rm", "-f", self.name], capture_output=True)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.stop()
