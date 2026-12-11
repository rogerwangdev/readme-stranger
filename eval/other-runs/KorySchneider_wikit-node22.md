# readme-stranger report: `https://github.com/KorySchneider/wikit`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 5 commands)

The install step and most usage examples worked as written, and the CLI produced the expected Wikipedia summaries. One example (`wikit linux -b`) failed in this non-GUI environment because it tries to open the browser, so the README could note that this flag requires a graphical/browser-capable setup.

## Findings

### 1. ℹ️ This example could not be completed in the current headless Linux environment because it attempts to open the default browser.
- **Category:** `other`  **README step:** Usage example: `wikit linux -b`
- **Fix:** Add a note that `-b`/`--browser` requires a GUI or browser-capable environment, or mark it as optional for headless systems.

```
Command: `wikit linux -b`
Error: `Error: Exited with code 3` from `opn` when trying to launch the browser.
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | readme | `pwd && ls -la && npm i wikit -g` | 0 | 4.5 |
| 2 | readme | `wikit wikipedia` | 0 | 0.9 |
| 3 | readme | `wikit empire state building` | 0 | 0.8 |
| 4 | readme | `wikit linux -b` | 1 | 0.4 |
| 5 | readme | `wikit jugo -l es --link -a` | 0 | 0.6 |
