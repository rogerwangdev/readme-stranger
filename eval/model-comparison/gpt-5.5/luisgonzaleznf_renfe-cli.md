# readme-stranger report: `https://github.com/luisgonzaleznf/renfe-cli`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.5, 20 commands)

The CLI installed and the quick-start commands worked after adding the uv tool directory to PATH and installing jq for the pipe example. The main README flow is usable, but a fresh Linux user will hit missing prerequisite/setup details before `renfe --help` and the jq example.

## Findings

### 1. ❌ After `uv tool install`, the `renfe` executable was installed in `/root/.local/bin`, which was not on PATH. The next README command failed as written.
- **Category:** `missing_step`  **README step:** Install: `renfe --help`
- **Fix:** After the `uv tool install` command, add a PATH step such as `export PATH="$HOME/.local/bin:$PATH"` or `uv tool update-shell` followed by opening a new shell/sourceing the shell config, before running `renfe --help`.

```
Command: `renfe --help`
Error: `bash: line 5: renfe: command not found`
Previous install output also warned: ``/root/.local/bin` is not on your PATH. To use installed tools, run `export PATH="/root/.local/bin:$PATH"` or `uv tool update-shell`.`
```

### 2. ⚠️ The pipe example requires jq, but the README does not list jq as a prerequisite or show how to install it. On the fresh machine the example failed until jq was installed separately.
- **Category:** `missing_system_tool`  **README step:** Quick start pipe example: `renfe search ... | jq -r ...`
- **Fix:** Mention that the pipe example needs jq and give an install hint, e.g. `sudo apt-get install jq`, or label jq as optional for that example.

```
Command: `renfe search Madrid Barcelona -d 2027-01-29 --after 08:00 --limit 2 \
  | jq -r '.trains[] | "\(.departure[11:16]) \(.service) \(.type) from \(.fares[0].price) €"'`
Error: `bash: line 6: jq: command not found`
Workaround: `apt-get update && apt-get install -y jq`, after which the example printed train summaries.
```

### 3. ℹ️ The README requires uv but does not show how to install it. On this fresh machine uv was not present, so I had to install it before the documented install command could be run.
- **Category:** `missing_dependency`  **README step:** Install prerequisites: "You need Python 3.12 or later and uv"
- **Fix:** Add a short uv installation note, e.g. `pip install uv` or link to uv's install command before `uv tool install ...`.

```
Command: `command -v python python3 pip pipx uv conda npm jq || true`
Output included only `/usr/local/bin/python`, `/usr/local/bin/python3`, `/usr/local/bin/pip`.
Workaround command: `pip install uv` succeeded.
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `export PATH="/root/.local/bin:$PATH"`  (during: Work around missing PATH step after uv tool install; exit 0)
- `renfe --help`  (during: Retry Install: renfe --help after adding ~/.local/bin to PATH; exit 0)
- `apt-get update && apt-get install -y jq`  (during: Work around missing jq for pipe example; exit 0)
- `renfe search Madrid Barcelona -d 2027-01-29 --after 08:00 --limit 2 \
  | jq -r '.trains[] | "\(.departure[11:16]) \(.service) \(.type) from \(.fares[0].price) €"'`  (during: Retry pipe example after installing jq; exit 0)
- `kill $(pgrep -f '/root/.local/bin/renfe watch 03081')`  (during: Stop background renfe watch process started for Quick start; exit 143)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `cd /work && command -v python python3 pip pipx uv conda npm jq \|\| true` | 0 | 0.2 |
| 2 | readme | `pip install uv` | 0 | 4.0 |
| 3 | readme | `uv tool install git+https://github.com/luisgonzaleznf/renfe-cli` | 0 | 1.2 |
| 4 | readme | `renfe --help` | 127 | 0.2 |
| 5 | workaround | `export PATH="/root/.local/bin:$PATH"` | 0 | 0.2 |
| 6 | workaround | `renfe --help` | 0 | 0.8 |
| 7 | readme | `renfe stations sevilla` | 0 | 0.6 |
| 8 | readme | `renfe search Madrid Barcelona --date 2027-01-29` | 0 | 3.1 |
| 9 | readme | `renfe search Atocha Sants -d tomorrow --after 17:00 --arrive-by 22:00 --limit 5` | 0 | 1.7 |
| 10 | readme | `renfe search MADRI BARCE -d 2027-02-05 --no-fares` | 0 | 0.8 |
| 11 | readme | `renfe open Madrid Barcelona -d 2027-01-29 --train 03081` | 0 | 0.7 |
| 12 | readme | `renfe delays` | 0 | 3.6 |
| 13 | readme | `renfe delays 37432` | 0 | 1.0 |
| 14 | readme | `renfe status 03081` | 0 | 1.0 |
| 15 | readme | `renfe watch 03081 > /tmp/renfe-watch.log 2>&1 &` | 0 | 0.2 |
| 16 | inspect | `sleep 5; cat /tmp/renfe-watch.log; pgrep -af 'renfe watch' \|\| true` | 0 | 5.2 |
| 17 | readme | `renfe search Madrid Barcelona -d 2027-01-29 --after 08:00 --limit 2 \   \| jq -r '.trains[] \| "\(.departure[11:16]) \(.` | 127 | 1.7 |
| 18 | workaround | `apt-get update && apt-get install -y jq` | 0 | 4.2 |
| 19 | workaround | `renfe search Madrid Barcelona -d 2027-01-29 --after 08:00 --limit 2 \   \| jq -r '.trains[] \| "\(.departure[11:16]) \(.` | 0 | 1.5 |
| 20 | workaround | `kill $(pgrep -f '/root/.local/bin/renfe watch 03081')` | 143 | 0.2 |
