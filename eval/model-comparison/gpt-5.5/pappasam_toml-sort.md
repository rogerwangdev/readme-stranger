# readme-stranger report: `https://github.com/pappasam/toml-sort`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.5, 18 commands)

Installation, CLI help, the documented command examples, and local development `make setup`/`make tests` all ran successfully. The only gap I hit is that the README’s deterministic formatted-output example is outdated for the current installed CLI: inline arrays are emitted without spaces inside the brackets.

## Findings

### 1. ⚠️ The README's formatted output example does not match the current `toml-sort` output for the exact unformatted input shown in the README. The tool removes spaces inside inline arrays, but the README shows those spaces preserved.
- **Category:** `other`  **README step:** Example: Formatted, sorted output / Examples: Stdin -> Stdout
- **Fix:** Update the README's “Formatted, sorted output” block to show `ports = [8001, 8001, 8002]` and `ports = [80]`, or document/configure the option needed to preserve spaces if that output is intended.

```
Command: `cat /tmp/input.toml | toml-sort`
Actual output included:
`ports = [8001, 8001, 8002]`
and
`ports = [80]`

README expected:
`ports = [ 8001, 8001, 8002 ]`
and
`ports = [ 80 ]`
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && python --version && pip --version` | 0 | 1.2 |
| 2 | readme | `pip install toml-sort` | 0 | 2.0 |
| 3 | readme | `toml-sort --help` | 0 | 0.4 |
| 4 | inspect | `ls` | 0 | 0.2 |
| 5 | inspect | `cat example.toml` | 0 | 0.2 |
| 6 | readme | `cat > /tmp/input.toml <<'EOF' # My great TOML example    title = "The example"  [[a-section.hello]] ports = [ 8001, 8001` | 0 | 0.2 |
| 7 | readme | `cat /tmp/input.toml \| toml-sort` | 0 | 0.3 |
| 8 | readme | `toml-sort -o /tmp/output.toml /tmp/input.toml` | 0 | 0.3 |
| 9 | inspect | `cat /tmp/output.toml` | 0 | 0.2 |
| 10 | readme | `cp /tmp/input.toml /tmp/input2.toml` | 0 | 0.2 |
| 11 | readme | `cp /tmp/input.toml /tmp/input3.toml` | 0 | 0.2 |
| 12 | readme | `toml-sort --check /tmp/input.toml /tmp/input2.toml /tmp/input3.toml` | 1 | 0.3 |
| 13 | readme | `toml-sort --in-place /tmp/input.toml /tmp/input2.toml` | 0 | 0.3 |
| 14 | inspect | `cat /tmp/input.toml` | 0 | 0.2 |
| 15 | inspect | `command -v poetry \|\| true; command -v make \|\| true` | 0 | 0.2 |
| 16 | readme | `pip install poetry` | 0 | 9.9 |
| 17 | readme | `make setup` | 0 | 5.7 |
| 18 | readme | `make tests` | 0 | 4.4 |
