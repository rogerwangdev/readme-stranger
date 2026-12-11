# readme-stranger report: `https://github.com/luisgonzaleznf/renfe-cli`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 14 commands)

The README’s install and quick-start commands all worked, but only after installing `uv` first because the documented prerequisite was missing from the machine. The CLI itself ran successfully and produced JSON outputs consistent with the README examples.

## Findings

### 1. ❌ The README assumes `uv` is already installed, but it was not available on this fresh machine, so the documented install command failed immediately.
- **Category:** `missing_system_tool`  **README step:** Install: `uv tool install git+https://github.com/luisgonzaleznf/renfe-cli`
- **Fix:** Add a prerequisite step showing how to install `uv`, or state that `uv` must already be on PATH before running the install command.

```
Command: `uv tool install git+https://github.com/luisgonzaleznf/renfe-cli`
Error: `bash: line 5: uv: command not found`
```

### 2. ⚠️ After installing `uv` with pip, the command still was not directly runnable from the shell because the installed executable directory was not on PATH. I had to invoke it through `python -m uv` and then export `/root/.local/bin` onto PATH to continue.
- **Category:** `missing_system_tool`  **README step:** Install: `uv tool install git+https://github.com/luisgonzaleznf/renfe-cli`
- **Fix:** Either instruct users to ensure `uv` is installed in a way that puts its executable on PATH, or document the PATH change needed after installation.

```
Command: `python -m uv tool install git+https://github.com/luisgonzaleznf/renfe-cli`
Output included: `Installed 1 executable: renfe` and `warning: "/root/.local/bin" is not on your PATH. To use installed tools, run \
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `cd /work && python -m pip install uv`  (during: Install uv because `uv` was missing; exit 0)
- `cd /work && ~/.local/bin/uv tool install git+https://github.com/luisgonzaleznf/renfe-cli`  (during: Install: retry `uv tool install ...` after installing uv; exit 127)
- `cd /work && python -m uv tool install git+https://github.com/luisgonzaleznf/renfe-cli`  (during: Install: run uv via python module; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `cd /work && python --version && ls -la && sed -n '1,220p' README.md` | 0 | 0.2 |
| 2 | readme | `cd /work && uv tool install git+https://github.com/luisgonzaleznf/renfe-cli` | 127 | 0.2 |
| 3 | workaround | `cd /work && python -m pip install uv` | 0 | 4.0 |
| 4 | workaround | `cd /work && ~/.local/bin/uv tool install git+https://github.com/luisgonzaleznf/renfe-cli` | 127 | 0.2 |
| 5 | workaround | `cd /work && python -m uv tool install git+https://github.com/luisgonzaleznf/renfe-cli` | 0 | 2.1 |
| 6 | readme | `cd /work && export PATH="/root/.local/bin:$PATH" && renfe --help` | 0 | 0.8 |
| 7 | readme | `cd /work && export PATH="/root/.local/bin:$PATH" && renfe stations sevilla` | 0 | 0.6 |
| 8 | readme | `cd /work && export PATH="/root/.local/bin:$PATH" && renfe search Madrid Barcelona --date 2027-01-29` | 0 | 3.0 |
| 9 | readme | `cd /work && export PATH="/root/.local/bin:$PATH" && renfe search Atocha Sants -d tomorrow --after 17:00 --arrive-by 22:0` | 0 | 1.7 |
| 10 | readme | `cd /work && export PATH="/root/.local/bin:$PATH" && renfe search MADRI BARCE -d 2027-02-05 --no-fares` | 0 | 0.9 |
| 11 | readme | `cd /work && export PATH="/root/.local/bin:$PATH" && renfe open Madrid Barcelona -d 2027-01-29 --train 03081` | 0 | 1.1 |
| 12 | readme | `cd /work && export PATH="/root/.local/bin:$PATH" && renfe delays` | 0 | 3.3 |
| 13 | readme | `cd /work && export PATH="/root/.local/bin:$PATH" && renfe status 03081` | 0 | 1.0 |
| 14 | readme | `cd /work && export PATH="/root/.local/bin:$PATH" && timeout 5 renfe watch 03081` | 124 | 5.3 |
