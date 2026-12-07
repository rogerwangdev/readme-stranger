# readme-stranger report: `https://github.com/AlTosterino/ADR-py`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 9 commands)

The install and the `adr init`/`adr new` examples worked, and the generated ADR files matched the described structure. However, the README’s `list` section is incomplete for this installed command-line tool: the documented `adr list` examples fail because the `adr` package as installed does not provide a `list` subcommand.

## Findings

### 1. ❌ The README documents a `list` command and gives usage examples, but the installed CLI does not include that command.
- **Category:** `missing_step`  **README step:** `list` command example: `adr list --config .adrpy.toml`
- **Fix:** Either add the missing `list` command to the project/release or remove the `list` documentation and examples from the README until the command exists.

```
Command: `cd /tmp/adrtest && adr list --config .adrpy.toml`
Error: `No such command 'list'.`
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `cd /work && python --version && ls -la && sed -n '1,220p' README.md` | 0 | 0.2 |
| 2 | inspect | `cd /work && sed -n '1,220p' pyproject.toml` | 0 | 0.2 |
| 3 | readme | `cd /work && pip install adr` | 0 | 4.0 |
| 4 | readme | `cd /work && adr --help` | 0 | 0.4 |
| 5 | readme | `cd /work && mkdir -p /tmp/adrtest && cd /tmp/adrtest && printf 'dir = "docs/adr"\n' > .adrpy.toml && adr init --config .` | 0 | 0.4 |
| 6 | readme | `cd /tmp/adrtest && adr init --config .adrpy.toml --status proposed --tag architecture --tag process` | 0 | 0.4 |
| 7 | readme | `cd /tmp/adrtest && adr new --config .adrpy.toml "Use PostgreSQL" --status proposed --tag database --tag persistence` | 0 | 0.4 |
| 8 | readme | `cd /tmp/adrtest && adr list --config .adrpy.toml` | 2 | 0.4 |
| 9 | inspect | `cd /tmp/adrtest && find . -maxdepth 3 -type f \| sort \| sed -n '1,50p' && echo '---' && find docs -maxdepth 3 -type f \` | 0 | 0.2 |
