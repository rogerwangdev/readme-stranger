# readme-stranger report: `https://github.com/Nirlep5252/codeforces-cli`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 8 commands)

The install and help commands worked, including the source install after adding `uv` locally. The authentication/config step is incomplete in this environment because `cf config` is interactive and cannot be completed without a browser/login flow.

## Findings

### 1. ⚠️ The README assumes `uv` is available, but it was not installed on this machine, so the documented command failed until I installed it separately.
- **Category:** `missing_dependency`  **README step:** 2. Install from source (using uv)
- **Fix:** Add a prerequisite note such as "Install uv first" or provide an alternative command using pip/venv that does not require uv.

```
Command: `git clone https://github.com/Nirlep5252/codeforces-cli /tmp/codeforces-cli && cd /tmp/codeforces-cli && uv sync`
Error: `bash: line 5: uv: command not found`
```

### 2. ℹ️ Authentication requires a real Codeforces login in a browser, which I cannot complete in this non-interactive environment.
- **Category:** `needs_secret`  **README step:** Authentication Note / `cf config`
- **Fix:** Add a non-interactive setup path for CI/headless environments, or clearly mark browser login as optional for testing only.

```
Command: `cd /tmp/codeforces-cli && cf config`
Output: `Enter your codeforces username: Aborted!`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `python -m pip install uv`  (during: 2. Install from source (using uv): need `uv` command after clone; exit 0)
- `source ~/.bashrc && cd /tmp/codeforces-cli && uv sync`  (during: 2. Install from source (using uv): rerun `uv sync` after installing `uv`; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python --version && pip --version` | 0 | 1.2 |
| 2 | readme | `pip install -U codeforces` | 0 | 10.8 |
| 3 | readme | `cf --help` | 0 | 0.9 |
| 4 | readme | `git clone https://github.com/Nirlep5252/codeforces-cli /tmp/codeforces-cli && cd /tmp/codeforces-cli && uv sync` | 127 | 0.6 |
| 5 | workaround | `python -m pip install uv` | 0 | 2.9 |
| 6 | workaround | `source ~/.bashrc && cd /tmp/codeforces-cli && uv sync` | 0 | 1.8 |
| 7 | readme | `cd /tmp/codeforces-cli && uv run cf --help` | 0 | 1.0 |
| 8 | readme | `cd /tmp/codeforces-cli && cf config` | 1 | 0.5 |
