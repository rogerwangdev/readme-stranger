# readme-stranger report: `https://github.com/hasinhayder/bookmark.py`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 8 commands)

The setup script ran successfully and the underlying Python tool works, but the README’s claim that you can immediately use the `bookmark` command after setup did not hold in this fresh shell. The installation only added configuration to `.bashrc`; in this session `goto` became available only after sourcing it, while `bookmark` was still not found because it is not installed as a standalone command.

## Findings

### 1. ❌ After following the README’s setup and sourcing `/root/.bashrc`, the `bookmark` command still was not available in the shell, so the quick-start test `bookmark` failed.
- **Category:** `wrong_command`  **README step:** Quick Start: restart your terminal and start teleporting
- **Fix:** Clarify that `bookmark` is not a shell command after setup, or change the setup to install an executable named `bookmark` on PATH. If the intended usage is `python3 bookmark.py`, say so explicitly.

```
Command: `source /root/.bashrc && cd /tmp/bookmark.py && bookmark --version`
Error: `bash: line 5: bookmark: command not found`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `cd /tmp/bookmark.py && source /root/.bashrc && source /tmp/bookmark.py/goto_function.sh && export BOOKMARK_SCRIPT_DIR=/tmp/bookmark.py && export PATH="$BOOKMARK_SCRIPT_DIR:$PATH" && bookmark --version`  (during: Work around missing bookmark command after setup by sourcing setup environment manually; exit 127)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | readme | `git clone https://github.com/hasinhayder/bookomark.py.git /tmp/bookmark.py && cd /tmp/bookmark.py && pwd && ls -la && ./` | 0 | 0.7 |
| 2 | readme | `source /root/.bashrc && cd /tmp/bookmark.py && bookmark --version` | 127 | 0.2 |
| 3 | inspect | `cd /tmp/bookmark.py && sed -n '1,220p' setup.sh && printf '\n---\n' && sed -n '1,220p' goto_function.sh` | 0 | 0.2 |
| 4 | inspect | `cd /tmp/bookmark.py && grep -n "bookmark()\\|export -f bookmark\\|BOOKMARK_SCRIPT_DIR\\|PATH=" -n setup.sh bookmark.py g` | 0 | 0.2 |
| 5 | inspect | `bash -lc 'echo SHELL=$SHELL; echo BASH_VERSION=$BASH_VERSION; source /root/.bashrc >/tmp/bashrc.log 2>&1; tail -n 20 /tm` | 0 | 0.2 |
| 6 | workaround | `cd /tmp/bookmark.py && source /root/.bashrc && source /tmp/bookmark.py/goto_function.sh && export BOOKMARK_SCRIPT_DIR=/t` | 127 | 0.3 |
| 7 | inspect | `cd /tmp/bookmark.py && sed -n '160,220p' setup.sh` | 0 | 0.2 |
| 8 | readme | `cd /tmp/bookmark.py && python3 bookmark.py --help \| sed -n '1,80p'` | 0 | 0.3 |
