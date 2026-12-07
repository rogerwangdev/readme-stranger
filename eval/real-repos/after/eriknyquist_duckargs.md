# readme-stranger report: `https://github.com/eriknyquist/duckargs`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 6 commands)

The install and the documented generation examples work as written. However, the README’s implied help invocation is incomplete: `duckargs --help` fails with an error, while the tool only accepts `-h` in this context.

## Findings

### 1. ⚠️ The README mentions `duckargs` as a command-line tool, but the natural help-style invocation `duckargs --help` fails instead of showing usage/help.
- **Category:** `wrong_command`  **README step:** Brief description / usage example
- **Fix:** Document the correct help invocation if `-h` is required, or update the tool so `--help` works as a normal help flag.

```
Command: `cd /work && duckargs --help`
Output: `Error: long option (--help) is not allowed without short option`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `cd /work && duckargs -h`  (during: Workaround after --help failed; checking help output; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `cd /work && python --version && pip --version && ls -la && sed -n '1,220p' README.rst` | 0 | 1.1 |
| 2 | readme | `cd /work && pip install duckargs` | 0 | 1.2 |
| 3 | readme | `cd /work && duckargs somestring -i --intval 99 -f --floatval 7.7 -q` | 0 | 0.2 |
| 4 | readme | `cd /work && duckargs-c somestring -i --intval 99 -f --floatval 7.7 -q` | 0 | 0.2 |
| 5 | readme | `cd /work && duckargs --help` | 0 | 0.3 |
| 6 | workaround | `cd /work && duckargs -h` | 0 | 0.3 |
