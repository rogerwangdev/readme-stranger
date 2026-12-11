# readme-stranger report: `https://github.com/bitranox/igittigitt`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.5, 37 commands)

Installation with the README's pip option worked, and the main library and CLI examples I ran behaved as documented. Two configuration helper commands listed in the README cannot be run as shown because they require options that the README does not mention at the point it tells users to run them.

## Findings

### 1. ⚠️ The README presents `igittigitt config-deploy` as the command to deploy editable configuration, but the command requires a `--target` option and exits with usage error when run literally.
- **Category:** `missing_step`  **README step:** Configuration: deploy editable copies with `igittigitt config-deploy` / Commands table: `config-deploy`
- **Fix:** Show the required target in the README, e.g. `igittigitt config-deploy --target user`, and mention valid targets (`app`, `host`, `user`).

```
Command: `igittigitt config-deploy`
Error: `Missing option '--target'. Choose from: app, host, user`
```

### 2. ⚠️ The README lists `igittigitt config-generate-examples` as the way to generate example config files, but the command requires a destination directory and fails when run literally.
- **Category:** `missing_step`  **README step:** Commands table: `config-generate-examples` / Logging section: see `config-generate-examples`
- **Fix:** Show the required destination option in the README, e.g. `igittigitt config-generate-examples --destination ./igittigitt-config-examples`.

```
Command: `igittigitt config-generate-examples`
Error: `Missing option '--destination'.`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `igittigitt config-deploy --target user`  (during: Configuration: deploy editable copies; exit 0)
- `rm -rf /tmp/igittigitt-config-examples && igittigitt config-generate-examples --destination /tmp/igittigitt-config-examples`  (during: Commands: config-generate-examples; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `cd /work && command -v pip pipx uv conda npm \|\| true` | 0 | 0.2 |
| 2 | readme | `pip install igittigitt` | 0 | 6.5 |
| 3 | readme | `mkdir -p /tmp/project` | 0 | 0.2 |
| 4 | readme | `python - <<'PY' import igittigitt  parser = igittigitt.IgnoreParser()  # discover and parse every .gitignore below base_` | 0 | 0.4 |
| 5 | readme | `python - <<'PY' import igittigitt parser = igittigitt.IgnoreParser() parser.match("/tmp/project/build/")  # a directory,` | 0 | 0.4 |
| 6 | readme | `rm -rf /tmp/src_tree /tmp/dst_tree && mkdir -p /tmp/src_tree && printf '*.log\n' > /tmp/src_tree/.gitignore && printf 'k` | 0 | 0.2 |
| 7 | readme | `cd /tmp && python - <<'PY' import shutil, igittigitt  parser = igittigitt.IgnoreParser() parser.parse_rule_files(base_di` | 0 | 0.4 |
| 8 | inspect | `find /tmp/dst_tree -maxdepth 1 -type f -printf '%f\n' \| sort` | 0 | 0.2 |
| 9 | readme | `mkdir -p /tmp/igittest` | 0 | 0.3 |
| 10 | readme | `python - <<'PY' import igittigitt base = '/tmp/igt' parser = igittigitt.IgnoreParser() for line in [     '*.log   ',    ` | 0 | 0.4 |
| 11 | readme | `rm -rf /tmp/inc_src_tree /tmp/inc_dst_tree && mkdir -p /tmp/inc_src_tree/pkg /tmp/inc_src_tree/docs && printf 'print(1)'` | 0 | 0.3 |
| 12 | readme | `cd /tmp && python - <<'PY' import shutil, igittigitt  inc = igittigitt.IncludeParser() inc.add_rule("*.py", base_path="i` | 0 | 0.4 |
| 13 | inspect | `find /tmp/inc_dst_tree -type f -printf '%P\n' \| sort` | 0 | 0.2 |
| 14 | readme | `rm -rf /tmp/cli_repo && mkdir -p /tmp/cli_repo/src && printf '*.log\nbuild/\n' > /tmp/cli_repo/.gitignore && printf 'x' ` | 0 | 0.3 |
| 15 | readme | `igittigitt check -C /tmp/cli_repo a.log src/main.py` | 0 | 0.9 |
| 16 | readme | `igittigitt check -C /tmp/cli_repo -v a.log` | 0 | 0.8 |
| 17 | readme | `cd /tmp/cli_repo && find . -type f \| igittigitt filter` | 0 | 0.7 |
| 18 | readme | `cd /tmp/cli_repo && find . -type f \| igittigitt filter --include -r '*.py'` | 0 | 0.9 |
| 19 | readme | `igittigitt filter -C /tmp/cli_repo a.log src/main.py` | 0 | 0.9 |
| 20 | readme | `igittigitt check -C /tmp/cli_repo build/` | 0 | 0.7 |
| 21 | readme | `cd /tmp/cli_repo && find . -print0 \| igittigitt filter -z \| xargs -0 printf '%s\n'` | 0 | 0.8 |
| 22 | readme | `cd /tmp/cli_repo && printf 'a.log\ntemp.tmp\nsrc/main.py\n' > paths.txt` | 0 | 0.2 |
| 23 | readme | `cd /tmp/cli_repo && igittigitt check -r '*.tmp' -f .gitignore --stdin < paths.txt` | 0 | 0.8 |
| 24 | readme | `igittigitt --version` | 0 | 0.8 |
| 25 | readme | `igittigitt --help` | 0 | 0.7 |
| 26 | readme | `igittigitt info` | 0 | 0.6 |
| 27 | readme | `igittigitt config` | 0 | 0.7 |
| 28 | readme | `igittigitt config-deploy` | 2 | 0.7 |
| 29 | inspect | `igittigitt config-deploy --help` | 0 | 0.8 |
| 30 | workaround | `igittigitt config-deploy --target user` | 0 | 0.9 |
| 31 | readme | `igittigitt config-generate-examples` | 2 | 0.9 |
| 32 | inspect | `igittigitt config-generate-examples --help` | 0 | 0.8 |
| 33 | workaround | `rm -rf /tmp/igittigitt-config-examples && igittigitt config-generate-examples --destination /tmp/igittigitt-config-examp` | 0 | 0.8 |
| 34 | readme | `igittigitt logdemo` | 0 | 0.8 |
| 35 | readme | `igittigitt logdemo --theme dark` | 0 | 0.6 |
| 36 | readme | `igittigitt --set performance.dir_cache_max=32768 filter -C /tmp/cli_repo` | 0 | 0.6 |
| 37 | readme | `igittigitt --set lib_log_rich.console_level=DEBUG info` | 0 | 0.6 |
