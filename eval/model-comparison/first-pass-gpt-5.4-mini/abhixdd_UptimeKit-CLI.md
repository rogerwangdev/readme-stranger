# readme-stranger report: `https://github.com/abhixdd/UptimeKit-CLI`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 7 commands)

The installation and non-interactive add commands worked, but the dashboard/status commands in the quick start do not run cleanly in this environment: they start an interactive Ink TUI and then error because raw mode is unsupported on non-TTY stdin. The README also omits any note that these commands require an interactive terminal, so a newcomer following it literally will hit that failure.

## Findings

### 1. ⚠️ The quick-start status commands fail in this non-interactive shell because they launch an Ink TUI that requires raw mode, so the documented example does not complete successfully here.
- **Category:** `other`  **README step:** Quick Start: `upkit status` / `upkit status 1`
- **Fix:** Add a note that `status`/`status <id>` are interactive TUI commands and must be run in a real terminal (TTY), or provide a non-interactive flag/output mode for quick-start examples.

```
Command: `upkit status`
Error: `Raw mode is not supported on the current process.stdin, which Ink uses as input stream by default.`
Command: `upkit status 1`
Error: `Raw mode is not supported on the current process.stdin, which Ink uses as input stream by default.`
```

### 2. ⚠️ The status view also emits a runtime React key warning (`Encountered two children with the same key`) during startup, which indicates the quick-start dashboard output is not clean as documented.
- **Category:** `other`  **README step:** Quick Start: `upkit status` / `upkit status 1`
- **Fix:** Fix the duplicate-key issue in the dashboard rendering path, or suppress/avoid the warning before presenting the status screen as a working quick-start example.

```
Command: `upkit status`
Output included: `Encountered two children with the same key, \\`...\\`. Keys should be unique...`
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && node -v && npm -v && cat README.md \| sed -n '1,220p'` | 0 | 0.5 |
| 2 | readme | `npm install -g uptimekit` | 0 | 11.4 |
| 3 | readme | `upkit start > /tmp/upkit-start.log 2>&1 &` | 0 | 0.3 |
| 4 | readme | `upkit add https://google.com -t http -i 30 -n "Google"` | 0 | 1.9 |
| 5 | readme | `upkit add https://api.dev.com -t http -i 30 -n "Dev API" -g dev` | 0 | 1.7 |
| 6 | readme | `upkit status` | 0 | 1.5 |
| 7 | readme | `upkit status 1` | 0 | 1.5 |
