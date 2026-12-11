# readme-stranger report: `.`

**Verdict: ❌ broken**  (model: gpt-5.4-mini, 4 commands)

The README cannot be followed literally in this environment as written: the documented install command fails because `readme-stranger` is not available from pip here, and the workflow also depends on tools that are not present (`docker`, `uv`). I stopped after the first required setup steps because the project cannot be run as described without extra setup not covered by the README.

## Findings

### 1. ❌ The documented plain-pip install command fails on this machine; the package is not available from pip here.
- **Category:** `wrong_command`  **README step:** Install: `pip install readme-stranger`
- **Fix:** Either publish the package to PyPI, or change the README to install from a source checkout / wheel / VCS URL that actually exists.

```
Command: `pip install readme-stranger`
Error: `ERROR: Could not find a version that satisfies the requirement readme-stranger (from versions: none)`
```

### 2. ❌ The README requires Docker, but the container used for this evaluation does not have the `docker` CLI installed.
- **Category:** `missing_system_tool`  **README step:** Requirements: Docker, installed and running (`docker info` should succeed)
- **Fix:** Document Docker as an external prerequisite more explicitly, or provide a non-Docker path for trying the project in environments where Docker is unavailable.

```
Command: `docker info >/tmp/docker_info.out 2>&1; ...`
Error: `bash: line 5: docker: command not found`
```

### 3. ❌ The README’s development/run-it-yourself commands assume `uv`, but it is not installed in this environment.
- **Category:** `missing_system_tool`  **README step:** Development/Run it yourself: `uv sync`
- **Fix:** Add `uv` as a prerequisite or provide equivalent pip/venv commands for users who do not already have it installed.

```
Command: `uv sync`
Error: `bash: line 5: uv: command not found`
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && sed -n '1,220p' README.md` | 0 | 0.2 |
| 2 | inspect | `python --version && pip --version && docker info >/tmp/docker_info.out 2>&1; ec=$?; cat /tmp/docker_info.out; exit $ec` | 127 | 1.1 |
| 3 | readme | `pip install readme-stranger` | 1 | 1.2 |
| 4 | readme | `export OPENAI_API_KEY=sk-fake-key && uv sync` | 127 | 0.2 |
