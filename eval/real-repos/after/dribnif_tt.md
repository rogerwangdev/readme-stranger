# readme-stranger report: `https://github.com/dribnif/tt`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 20 commands)

Most of the README worked as written: installation, starting/stopping time boxes, notes, CSV/report/day views, and calview all ran successfully. One documented step failed because the README assumes an editor is installed, but this machine had no `vim`, so `tt edit` could not run until I used a workaround.

## Findings

### 1. ❌ The README tells the user to run `EDITOR=vim tt edit`, but on a fresh Linux machine `vim` is not installed, so the command fails immediately.
- **Category:** `missing_system_tool`  **README step:** Change entries / edit
- **Fix:** Either document that an editor such as vim must already be installed, or change the setup instructions to use a safer default like `EDITOR=true`/`EDITOR=${EDITOR:-vi}` only if present, or mention how to install an editor before using `tt edit`. 

```
Command: `unset TT_CURRENT_DAY
export SHEET_FILE=/tmp/tt-sheet.json
EDITOR=vim tt edit`
Error: `/bin/sh: 1: vim: not found`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `export SHEET_FILE=/tmp/tt-sheet.json
export EDITOR=true
tt edit`  (during: Change entries / edit; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python3 --version && python3 -m pip --version` | 0 | 1.0 |
| 2 | readme | `python3 -m pip install tt-time-tracker` | 0 | 1.8 |
| 3 | readme | `export EDITOR=vim export SHEET_FILE=/tmp/tt-sheet.json tt start my-project 14:15` | 0 | 0.3 |
| 4 | readme | `tt note 'Got the business folk to talk to IT. Went well.'` | 0 | 0.3 |
| 5 | readme | `tt stop now` | 0 | 0.3 |
| 6 | readme | `tt start my-project 0915` | 0 | 0.3 |
| 7 | readme | `tt stop 1020` | 0 | 0.3 |
| 8 | readme | `tt status` | 1 | 0.3 |
| 9 | readme | `export TT_CURRENT_DAY=2023-08-30 tt start future-task 00:00` | 0 | 0.3 |
| 10 | readme | `tt note "Hoverboarding isn't what it used to be"` | 0 | 0.3 |
| 11 | readme | `tt note "Also, I'm probably sleeping right now"` | 0 | 0.3 |
| 12 | readme | `tt stop 07:00` | 0 | 0.3 |
| 13 | readme | `unset TT_CURRENT_DAY export SHEET_FILE=/tmp/tt-sheet.json EDITOR=vim tt edit` | 1 | 0.3 |
| 14 | inspect | `python3 - <<'PY' from pathlib import Path import shutil print(shutil.which('vi')) print(shutil.which('nano')) PY` | 0 | 0.3 |
| 15 | workaround | `export SHEET_FILE=/tmp/tt-sheet.json export EDITOR=true tt edit` | 0 | 0.3 |
| 16 | readme | `tt log` | 0 | 0.3 |
| 17 | readme | `tt csv` | 0 | 0.3 |
| 18 | readme | `tt report my-project` | 0 | 0.3 |
| 19 | readme | `tt day` | 0 | 0.3 |
| 20 | readme | `tt calview 7` | 0 | 0.3 |
