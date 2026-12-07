# readme-stranger report: `https://github.com/AlTosterino/ADR-py`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 11 commands)

The install and the init/new commands worked after creating the config file, but the README’s `adr list` examples do not work because this installed `adr` package has no `list` command. The first `adr init --config .adrpy.toml` also failed until the config file was created, so the README is missing a step for that example.

## Findings

### 1. ❌ The README tells the user to run `adr init --config .adrpy.toml`, but it never tells them to create `.adrpy.toml` first. Running the command as written fails because the file does not exist.
- **Category:** `missing_step`  **README step:** Configuration and metadata: `adr init --config .adrpy.toml` example
- **Fix:** Add a step before the example showing how to create `.adrpy.toml`, or change the example to use an existing configuration file path.

```
Command: `adr init --config .adrpy.toml`
Error: `ConfigurationError: Configuration file does not exist: /work/.adrpy.toml`
```

### 2. ❌ The README documents a `list` subcommand and gives three examples, but the installed `adr` CLI does not provide that command.
- **Category:** `wrong_command`  **README step:** How to Use / Commands section: `adr list`
- **Fix:** Either add the missing `list` command to the package/release or remove/update the README to match the shipped CLI.

```
Command: `adr list`
Error: `No such command 'list'.`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `cd /work && cat > .adrpy.toml <<'EOF'
dir = "docs/adr"
EOF
adr init --config .adrpy.toml`  (during: `adr init --config .adrpy.toml` after creating the config file from the README example; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `python --version && cd /work && ls -la && sed -n '1,220p' README.md` | 0 | 0.2 |
| 2 | readme | `cd /work && pip install adr` | 0 | 5.6 |
| 3 | readme | `cd /work && adr --help` | 0 | 0.5 |
| 4 | readme | `cd /work && mkdir -p docs/adr && adr init docs/adr` | 0 | 0.4 |
| 5 | readme | `cd /work && adr init --config .adrpy.toml` | 1 | 0.6 |
| 6 | workaround | `cd /work && cat > .adrpy.toml <<'EOF' dir = "docs/adr" EOF adr init --config .adrpy.toml` | 0 | 0.4 |
| 7 | readme | `cd /work && adr init --config .adrpy.toml --status proposed --tag architecture --tag process` | 0 | 0.4 |
| 8 | readme | `cd /work && adr new --config .adrpy.toml "Use PostgreSQL" --status proposed --tag database --tag persistence` | 0 | 0.4 |
| 9 | readme | `cd /work && adr list` | 2 | 0.4 |
| 10 | readme | `cd /work && adr list docs/adr` | 2 | 0.4 |
| 11 | readme | `cd /work && adr list --config .adrpy.toml` | 2 | 0.5 |
