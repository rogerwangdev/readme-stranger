# readme-stranger report: `https://github.com/Nirlep5252/codeforces-cli`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 8 commands)

The pip install path and the documented source-install path both ultimately worked, and `cf --help` matched the README’s described commands. However, I had to install `uv` separately because the README assumes it is already available, so a newcomer following the source-install instructions would hit a command-not-found error.

## Findings

### 1. ❌ The README tells the user to run `uv sync`, but `uv` is not installed or provided by the setup instructions on a fresh machine.
- **Category:** `missing_dependency`  **README step:** Install from source (using uv)
- **Fix:** Add a prerequisite step for installing uv, or change the source-install instructions to use a tool that is already guaranteed to be present (for example, `pip install uv` before `uv sync`).

```
Command: `cd /tmp && git clone https://github.com/Nirlep5252/codeforces-cli && cd ./codeforces-cli && uv sync`
Error: `bash: line 5: uv: command not found`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `pip install uv`  (during: Make `uv` available so the README's source-install step can continue; exit 0)
- `source ~/.bashrc >/dev/null 2>&1 || true; cd /tmp/codeforces-cli && uv sync`  (during: Continue the README source-install step after making `uv` available; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `command -v pip pipx uv conda npm` | 0 | 0.2 |
| 2 | inspect | `cd /work && ls -la && echo '---' && sed -n '1,220p' README.md` | 0 | 0.2 |
| 3 | readme | `cd /work && pip install -U codeforces` | 0 | 9.9 |
| 4 | readme | `cf --help` | 0 | 0.6 |
| 5 | readme | `cd /tmp && git clone https://github.com/Nirlep5252/codeforces-cli && cd ./codeforces-cli && uv sync` | 127 | 0.5 |
| 6 | workaround | `pip install uv` | 0 | 2.6 |
| 7 | workaround | `source ~/.bashrc >/dev/null 2>&1 \|\| true; cd /tmp/codeforces-cli && uv sync` | 0 | 1.7 |
| 8 | readme | `cd /tmp/codeforces-cli && uv run cf --help` | 0 | 1.0 |
