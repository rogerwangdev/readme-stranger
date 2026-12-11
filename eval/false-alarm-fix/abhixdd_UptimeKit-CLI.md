# readme-stranger report: `https://github.com/abhixdd/UptimeKit-CLI`

**Verdict: ✅ works**  (model: gpt-5.5, 39 commands)

Installation and the basic add/start commands worked from a fresh Node 22 machine. The dashboard/status commands could not be validated in this non-interactive environment because they are an Ink TUI that requires terminal raw mode; the README does not warn that these commands require an interactive TTY.

## Findings

### 1. ℹ️ The README presents `upkit status` and related commands as normal CLI commands, but they launch an interactive Ink TUI that requires raw-mode stdin. In a non-interactive shell they render briefly and then error, so automated/headless users cannot use the documented status examples as written.
- **Category:** `other`  **README step:** Quick Start: View dashboard / View detailed stats / View only monitors in a specific group
- **Fix:** Mention in the README that status/dashboard/detail views require an interactive terminal/TTY, and document a non-interactive output mode if one exists (for example `--json`, `--no-tui`, or similar).

```
Command: `upkit status`
Key output: `ERROR Raw mode is not supported on the current process.stdin, which Ink uses as input stream by default.`
The same raw-mode error occurred for `upkit status 1`, `upkit status -g dev`, `upkit st`, and `uptimekit status 1`.
```

### 2. ℹ️ The README lists `clear` and `reset` as direct commands, but they prompt for confirmation. In this non-interactive environment they only printed the prompt and did not proceed, so headless users need guidance on whether a force/yes option exists.
- **Category:** `other`  **README step:** Commands/Monitors: uptimekit clear / reset
- **Fix:** Document that `clear` and `reset` are interactive confirmation commands, and if supported, add the non-interactive form such as a `--yes`/`--force` flag.

```
Command: `uptimekit clear`
Output: `This will delete all monitors and heartbeats. Are you sure? (y/n):`
Command: `uptimekit reset`
Output: `This will delete all monitors and heartbeat data. Continue? (y/N):`
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && node --version && npm --version` | 0 | 0.5 |
| 2 | readme | `npm install -g uptimekit` | 0 | 10.3 |
| 3 | readme | `upkit start` | 0 | 1.4 |
| 4 | readme | `upkit add https://google.com -t http -i 30 -n "Google"` | 0 | 1.5 |
| 5 | readme | `upkit add https://api.dev.com -t http -i 30 -n "Dev API" -g dev` | 0 | 1.3 |
| 6 | readme | `upkit status` | 0 | 1.6 |
| 7 | readme | `upkit status 1` | 0 | 1.4 |
| 8 | readme | `upkit status -g dev` | 0 | 1.5 |
| 9 | readme | `upkit group` | 0 | 1.3 |
| 10 | inspect | `ps -p 203 -f; ls -la ~/.uptimekit; find ~/.uptimekit -maxdepth 2 -type f -printf '%p %s\n'` | 0 | 0.2 |
| 11 | inspect | `cat ~/.uptimekit/daemon.log` | 0 | 0.2 |
| 12 | readme | `upkit st` | 0 | 1.5 |
| 13 | readme | `uptimekit start` | 0 | 1.3 |
| 14 | readme | `uptimekit stop` | 0 | 1.4 |
| 15 | readme | `upkit stop` | 1 | 1.3 |
| 16 | readme | `upkit start` | 0 | 1.3 |
| 17 | readme | `uptimekit add https://example.com -t http -i 60 -n "Example"` | 0 | 1.4 |
| 18 | readme | `upkit add https://example.org -t http -i 60 -n "Example Org"` | 0 | 1.7 |
| 19 | readme | `uptimekit status 1` | 0 | 1.5 |
| 20 | readme | `uptimekit delete 2` | 0 | 1.4 |
| 21 | readme | `upkit del 3` | 0 | 1.3 |
| 22 | readme | `uptimekit clear` | 0 | 1.4 |
| 23 | readme | `upkit clr` | 0 | 1.5 |
| 24 | readme | `uptimekit reset` | 0 | 1.3 |
| 25 | readme | `upkit reset` | 0 | 1.3 |
| 26 | readme | `uptimekit group list` | 0 | 1.4 |
| 27 | readme | `uptimekit notif enable` | 0 | 1.5 |
| 28 | readme | `upkit notif enable` | 0 | 1.4 |
| 29 | readme | `uptimekit notif disable` | 0 | 1.5 |
| 30 | readme | `upkit notif disable` | 0 | 1.4 |
| 31 | readme | `uptimekit notif status` | 0 | 1.3 |
| 32 | readme | `upkit notif status` | 0 | 1.4 |
| 33 | readme | `upkit add https://example.com -t http -i 30` | 0 | 1.4 |
| 34 | readme | `upkit add 8.8.8.8 -t icmp -i 10` | 0 | 1.3 |
| 35 | readme | `upkit add google.com -t dns -i 60` | 0 | 1.3 |
| 36 | readme | `upkit add example.com -t ssl -i 3600 -n "Example SSL"` | 0 | 1.4 |
| 37 | readme | `upkit add https://api.dev.com -t http -i 30 -n "Dev API" -g dev` | 0 | 1.3 |
| 38 | readme | `upkit add https://api.staging.com -t http -i 30 -n "Staging API" -g staging` | 0 | 1.3 |
| 39 | readme | `upkit add https://api.prod.com -t http -i 30 -n "Prod API" -g production` | 0 | 1.3 |
