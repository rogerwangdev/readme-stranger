# readme-stranger report: `https://github.com/deeplook/sparklines`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 9 commands)

The README’s installation and usage commands all ran successfully on a fresh Linux machine. However, several example outputs in the README do not exactly match what the current package prints, especially for the Python examples and the negative-data rendering under this environment.

## Findings

### 1. ⚠️ The first Python example's shown output does not match the current installed package output.
- **Category:** `other`  **README step:** Usage -> Python examples
- **Fix:** Update the README example output to match the current library behavior, or explain the version-specific difference.

```
Command: `python - <<'PY' ...` 
Observed: `▁▃▄▆█ ▄▃▁`
README shows: `▁▃▅▆█ ▅▃▁`
```

### 2. ⚠️ The mixed/negative dataset example renders with ANSI reverse-video escapes in this terminal, not the plain Unicode bars shown in the README.
- **Category:** `other`  **README step:** Usage -> Mixed and negative datasets example
- **Fix:** Clarify that the output depends on terminal color support, or show the ANSI-colored rendering expected in a modern terminal.

```
Command: `python - <<'PY' ...` 
Observed second line contains `\x1b[7m...\x1b[0m` reverse-video sequences rather than the plain `▔▀▔` line shown in the README.
```

### 3. ⚠️ The all-negative row in the `-n auto` example is shown with ANSI reverse-video escapes in this environment, while the README shows plain inverted glyphs.
- **Category:** `other`  **README step:** Usage -> -n auto console example
- **Fix:** Either document the terminal dependency for inverted bars or update the example output to match the actual rendering.

```
Command: `sparklines -n auto 1 2 3 -1 -2 -3 0 4 5 6` 
Observed last line contains `\x1b[7m...\x1b[0m` escape codes.
```

### 4. ⚠️ The last line of the `-n 2:1` example does not match the README output.
- **Category:** `other`  **README step:** Usage -> -n 2:1 console example
- **Fix:** Update the sample output to match the current rendering, including any ANSI escape sequences or fallback behavior.

```
Command: `sparklines -n 2:1  1 2 3 -1 -2 -3 0 4 5 6` 
Observed last line: `   \x1b[7m▅\x1b[0m\x1b[7m▂\x1b[0m█    ` vs README: `   ▔▀█`
```

### 5. ⚠️ The `--zero up` example output differs from the README and includes ANSI reverse-video formatting on the negative row.
- **Category:** `other`  **README step:** Usage -> --zero up console example
- **Fix:** Document terminal-dependent ANSI rendering or refresh the example output for the current release.

```
Command: `sparklines --zero up   0 1 2 -1 -2 0` 
Observed output includes `\x1b[7m▄\x1b[0m█` on the second row, not the plain `   ▀█` shown in the README.
```

### 6. ⚠️ The `--zero none` example output does not match the README’s shown spacing and the negative row is ANSI-formatted.
- **Category:** `other`  **README step:** Usage -> --zero none console example
- **Fix:** Update the example output and explain how terminal capabilities affect the display.

```
Command: `sparklines --zero none 0 1 2 -1 -2 0` 
Observed: ` ▄█   ` with ANSI reverse-video on the second row; README shows ` ▄█` and `   ▀█`.
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python --version && pip --version` | 0 | 1.3 |
| 2 | readme | `pip install sparklines` | 0 | 1.9 |
| 3 | readme | `python - <<'PY' from sparklines import sparklines for line in sparklines([1, 2, 3, 4, 5.0, None, 3, 2, 1]):     print(li` | 0 | 0.3 |
| 4 | readme | `python - <<'PY' from sparklines import sparklines  data = [50, 30, 80, -20, -60, -10, 40, 10] for line in sparklines(dat` | 0 | 0.3 |
| 5 | readme | `sparklines -n auto 1 2 3 -1 -2 -3 0 4 5 6` | 0 | 0.3 |
| 6 | readme | `sparklines -n 2:1  1 2 3 -1 -2 -3 0 4 5 6` | 0 | 0.3 |
| 7 | readme | `sparklines --zero up   0 1 2 -1 -2 0` | 0 | 0.3 |
| 8 | readme | `sparklines --zero none 0 1 2 -1 -2 0` | 0 | 0.3 |
| 9 | readme | `TERM=dumb sparklines 1 -1 2 -2` | 0 | 0.3 |
