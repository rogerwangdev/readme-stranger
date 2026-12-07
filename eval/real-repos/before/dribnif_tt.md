# readme-stranger report: `https://github.com/dribnif/tt`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 13 commands)

The README gets a newcomer through install and the basic tracking/reporting commands, but a couple of documented steps fail in a fresh environment. In particular, the first command that writes state assumes the custom SHEET_FILE directory already exists, and the documented editor example uses vim even though it is not installed on this machine.

## Findings

### 1. ❌ The first stateful command failed because the custom database path pointed to a directory that did not exist yet.
- **Category:** `wrong_order`  **README step:** Usage: start a new time box
- **Fix:** Add a step before the first `tt start` telling users to create the parent directory for `SHEET_FILE`, or choose a default location that exists.

```
`tt start fav-customer 12:15` -> `FileNotFoundError: [Errno 2] No such file or directory: '/home/johnson/timesheets/time-entries.json'`
```

### 2. ⚠️ The README suggests `EDITOR=vim`, but `vim` is not available on this fresh Linux machine, so `tt edit` fails immediately.
- **Category:** `missing_system_tool`  **README step:** Change entries with EDITOR
- **Fix:** Either recommend an editor that is commonly installed on the target system or explicitly note that the user must install their chosen editor before using `tt edit`.

```
`tt edit` -> `/bin/sh: 1: vim: not found`
```

### 3. ⚠️ After switching to `nano`, `tt edit` still could not be completed in this non-interactive terminal because the editor requires a TTY.
- **Category:** `wrong_command`  **README step:** Change entries with EDITOR
- **Fix:** Document a non-interactive way to exercise `tt edit` in headless environments, or note that this step requires an interactive terminal session.

```
`tt edit` -> `Standard input is not a terminal`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `mkdir -p /home/johnson/timesheets && export EDITOR='vim'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt start fav-customer 12:15`  (during: Usage: start a new time box; exit 0)
- `which nano || which vi || apt-get update && apt-get install -y nano`  (during: Change entries with EDITOR; exit 0)
- `export EDITOR='nano'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt edit`  (during: Change entries with EDITOR; exit 1)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python3 --version && sed -n '1,260p' README.md` | 0 | 0.2 |
| 2 | readme | `python3 -m pip install tt-time-tracker` | 0 | 3.4 |
| 3 | readme | `export EDITOR='vim'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt start fav-customer 12:15` | 1 | 0.4 |
| 4 | workaround | `mkdir -p /home/johnson/timesheets && export EDITOR='vim'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'` | 0 | 0.3 |
| 5 | readme | `export EDITOR='vim'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt status` | 0 | 0.3 |
| 6 | readme | `export EDITOR='vim'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt stop now` | 0 | 0.3 |
| 7 | readme | `export EDITOR='vim'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt note "implement new user authent` | 1 | 0.3 |
| 8 | readme | `export EDITOR='vim'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt ect` | 1 | 0.3 |
| 9 | readme | `export EDITOR='vim'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt tag private` | 1 | 0.3 |
| 10 | readme | `export EDITOR='vim'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt edit` | 1 | 0.3 |
| 11 | workaround | `which nano \|\| which vi \|\| apt-get update && apt-get install -y nano` | 0 | 4.5 |
| 12 | workaround | `export EDITOR='nano'; export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt edit` | 1 | 0.3 |
| 13 | readme | `export SHEET_FILE='/home/johnson/timesheets/time-entries.json'; tt log; tt csv; tt report fav-customer; tt day; tt calvi` | 0 | 0.5 |
