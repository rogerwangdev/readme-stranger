# readme-stranger report: `https://github.com/pappasam/toml-sort`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 5 commands)

The README got me through installation and the documented CLI usage, and `toml-sort --help` matched the advertised interface. The example file also sorted successfully, but the README’s shown example output does not match the repository’s bundled `example.toml` contents.

## Findings

### 1. ⚠️ The bundled example file sorts successfully, but its actual output differs from the README’s example output. The repository’s `example.toml` contains extra keys (`Date` and `Noodle`) and different table ordering than the README example, so a newcomer following the README cannot reproduce the shown sample output exactly.
- **Category:** `other`  **README step:** Command line usage example: toml-sort example.toml
- **Fix:** Either update `example.toml` to match the README example input exactly, or revise the README’s example output to reflect the bundled file’s actual contents.

```
Command: `toml-sort example.toml`
Output included:
`Date = "hello"`
`Noodle = "Noodle"`
while the README’s formatted output for the example omits those keys.
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `python --version && pwd && ls -la && sed -n '1,220p' README.md` | 0 | 0.2 |
| 2 | readme | `pip install toml-sort` | 0 | 2.0 |
| 3 | readme | `toml-sort --help` | 0 | 0.3 |
| 4 | readme | `toml-sort example.toml` | 0 | 0.3 |
| 5 | inspect | `sed -n '1,220p' example.toml` | 0 | 0.2 |
