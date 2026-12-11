# readme-stranger report: `https://github.com/bitranox/igittigitt`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 12 commands)

The core install and main quickstart commands work, including `check`, `filter`, and include mode. One README example for `check -r '*.tmp' -f .gitignore --stdin` is incomplete as written because it supplies no input, so it exits 1 with no output; providing an input path makes it behave as expected.

## Findings

### 1. ⚠️ The example `igittigitt check -r '*.tmp' -f .gitignore --stdin` does not include any path input, so running it literally yields exit status 1 and no output instead of demonstrating a match.
- **Category:** `missing_step`  **README step:** CLI usage -> inline rules and explicit ignore files
- **Fix:** Add an example input source, e.g. `printf 'x.tmp\n' | igittigitt check -r '*.tmp' -f .gitignore --stdin` or redirect from a file containing sample paths.

```
Command: `igittigitt check -r '*.tmp' -f .gitignore --stdin < /dev/null`
Result: `exit code: 1`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `printf 'x.tmp
' | igittigitt check -r '*.tmp' -f .gitignore --stdin`  (during: Work around the README's --stdin example by providing an input path to verify behavior; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `command -v pip pipx uv conda npm \|\| true` | 0 | 0.2 |
| 2 | inspect | `pwd && ls -la && sed -n '1,220p' README.md` | 0 | 0.2 |
| 3 | readme | `python -m venv /tmp/igittigitt-venv && . /tmp/igittigitt-venv/bin/activate && pip install -e .` | 0 | 10.2 |
| 4 | readme | `igittigitt --help` | 0 | 0.8 |
| 5 | readme | `igittigitt check -C /work a.log src/main.py` | 0 | 0.7 |
| 6 | readme | `igittigitt check -C /work -v a.log` | 0 | 0.7 |
| 7 | readme | `find . -type f \| igittigitt filter` | 0 | 0.7 |
| 8 | readme | `igittigitt filter --include -r '*.py' <<'EOF' a.py b.txt src/c.py EOF` | 0 | 0.6 |
| 9 | readme | `igittigitt filter -C /work a.log src/main.py` | 0 | 0.6 |
| 10 | readme | `igittigitt check -C /work build/` | 0 | 0.6 |
| 11 | readme | `igittigitt check -r '*.tmp' -f .gitignore --stdin < /dev/null` | 1 | 0.7 |
| 12 | workaround | `printf 'x.tmp ' \| igittigitt check -r '*.tmp' -f .gitignore --stdin` | 0 | 0.7 |
