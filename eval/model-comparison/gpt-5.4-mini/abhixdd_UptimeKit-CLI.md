# readme-stranger report: `https://github.com/abhixdd/UptimeKit-CLI`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 8 commands)

The install and non-interactive CLI commands worked, and I was able to start the daemon and add monitors as documented. However, the dashboard/detail-view commands in the Quick Start do not work in this non-TTY environment as written: they crash with Ink raw-mode errors instead of showing usable output.

## Findings

### 1. ❌ The documented dashboard command fails in this environment instead of showing the monitor dashboard output the README promises.
- **Category:** `other`  **README step:** Quick Start: `upkit status`
- **Fix:** Document that `upkit status` requires an interactive TTY, or provide a non-interactive/status-summary flag suitable for terminal-less environments.

```
Command: `upkit status`
Error line: `ERROR Raw mode is not supported on the current process.stdin, which Ink uses as input stream by default.`
```

### 2. ❌ The documented detailed stats command also fails in this environment with the same Ink raw-mode error, so the Quick Start cannot be completed non-interactively as written.
- **Category:** `other`  **README step:** Quick Start: `upkit status 1`
- **Fix:** Document the TTY requirement for `status <id>` or offer an alternative non-interactive command/output mode in the README.

```
Command: `upkit status 1`
Error line: `ERROR Raw mode is not supported on the current process.stdin, which Ink uses as input stream by default.`
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && command -v pip pipx uv conda npm && cat package.json \| sed -n '1,220p'` | 0 | 0.3 |
| 2 | readme | `npm install -g uptimekit` | 0 | 9.1 |
| 3 | readme | `upkit start > /tmp/uptimekit.log 2>&1 &` | 0 | 0.2 |
| 4 | inspect | `sleep 3; tail -n 40 /tmp/uptimekit.log` | 0 | 3.3 |
| 5 | readme | `upkit add https://google.com -t http -i 30 -n "Google"` | 0 | 1.3 |
| 6 | readme | `upkit add https://api.dev.com -t http -i 30 -n "Dev API" -g dev` | 0 | 1.3 |
| 7 | readme | `upkit status` | 0 | 1.5 |
| 8 | readme | `upkit status 1` | 0 | 1.4 |
