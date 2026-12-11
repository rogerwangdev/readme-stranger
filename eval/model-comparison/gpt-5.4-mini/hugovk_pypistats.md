# readme-stranger report: `https://github.com/hugovk/pypistats`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 9 commands)

The README’s installation and CLI examples worked, and the documented commands produced usable output. However, the numeric example outputs in the README do not match current live results, which makes the examples inaccurate as written.

## Findings

### 1. ⚠️ The documented sample output for `pypistats recent pillow` no longer matches the live command output. The README shows `5,537,706 / 225,816,599 / 58,094,476`, but the command returned much larger current values.
- **Category:** `other`  **README step:** Example command-line use: Get recent downloads
- **Fix:** Update the example output to current values or note that the numbers are illustrative and time-sensitive.

```
Command: `pypistats recent pillow`
Output: `27,554,246 │ 719,824,819 │ 174,965,972`
```

### 2. ⚠️ The documented sample output for `pypistats python_minor pillow --last-month` no longer matches the live command output. The README shows a different distribution and date range than the command returned.
- **Category:** `other`  **README step:** Example command-line use: Get version downloads
- **Fix:** Refresh the example output with current results or label it as an example that may change over time.

```
Command: `pypistats python_minor pillow --last-month`
Output: top rows included `3.12 36.79% 261,662,580` and `Date range: 2026-11-01 - 2026-11-30`, not the README’s sample table.
```

### 3. ⚠️ The documented Markdown output for `pypistats python_minor pillow --last-month --format md` no longer matches the live command output.
- **Category:** `other`  **README step:** Example command-line use: Markdown format example
- **Fix:** Regenerate the Markdown example or state that output will vary with live data.

```
Command: `pypistats python_minor pillow --last-month --format md`
Output: markdown table with `3.12 36.79% 261,662,580` and `Date range: 2026-11-01 - 2026-11-30`, differing from the README example.
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `command -v pip pipx uv conda npm` | 0 | 0.2 |
| 2 | inspect | `pwd && ls -la && sed -n '1,220p' README.md` | 0 | 0.3 |
| 3 | readme | `python3 -m pip install --upgrade pypistats` | 0 | 3.4 |
| 4 | readme | `pypistats --help` | 0 | 0.3 |
| 5 | readme | `pypistats recent --help` | 0 | 0.3 |
| 6 | readme | `pypistats recent pillow` | 0 | 0.5 |
| 7 | readme | `pypistats python_minor --help` | 0 | 0.3 |
| 8 | readme | `pypistats python_minor pillow --last-month` | 0 | 0.6 |
| 9 | readme | `pypistats python_minor pillow --last-month --format md` | 0 | 0.3 |
