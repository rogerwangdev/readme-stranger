# readme-stranger report: `https://github.com/Nirlep5252/codeforces-cli`

**Verdict: ❌ broken**  (model: gpt-5.5, 33 commands)

The pip install and `cf --help` worked, and parsing/running sample tests could be made to work after manually creating configuration. However, the README does not get a fresh Linux user through authentication/configuration without extra undocumented setup, one advertised contest command crashed, and `--lang` needs an undocumented boilerplate setup.

## Findings

### 1. ❌ Using an ongoing contest ID from `cf contests` crashed instead of showing the contest problems.
- **Category:** `other`  **README step:** Current commands: `cf contests {ID}` - view all the problems of an ongoing contest
- **Fix:** Fix the contest problem-list parser for current Codeforces pages, or update the README to describe the supported contest types/IDs and a reliable example that works.

```
Command: `cf contests 2291`
Key failure:
`AttributeError: 'NoneType' object has no attribute 'contents'`
```

### 2. ⚠️ The README says Chrome is required, but gives no install/setup instructions. On a fresh Linux image no Chrome/Chromium executable was present, so `cf config` could not complete and I had to manually create the config file to continue.
- **Category:** `missing_system_tool`  **README step:** Authentication Note / Current commands: `cf config`
- **Fix:** Add a prerequisite/install step for Chrome or Chromium on Linux, and state that authentication commands require a graphical browser session. Also document any supported non-interactive config options separately from the browser login requirement.

```
Command: `command -v google-chrome chromium chromium-browser || true` produced no output.
Command: `printf 'fakeuser\n/tmp/cf\n' | cf config` ended with:
`Opening browser for login...`
`ERROR: Login failed.`
`Details: Binary Location Must be a String`
```

### 3. ⚠️ The optional `--lang` flag requires a boilerplate template file, but the README does not mention where to put it or what it should be named.
- **Category:** `missing_step`  **README step:** Current commands: `cf parse {Contest ID} {Problem ID | Optional} {--lang | Optional}`
- **Fix:** Document the boilerplate setup, e.g. create `~/cf_boilerplates/template.cpp` before using `--lang cpp`, or clarify that `--lang` only works after configuring templates.

```
Command: `cf parse 2291 a --lang cpp`
Output included:
`ERROR: No boilerplate file found for `cpp`.`
```

### 4. ℹ️ `cf edit` prompts interactively for an editor. In a non-interactive environment this aborts, and the README does not show the non-interactive `--editor` form.
- **Category:** `other`  **README step:** Current commands: `cf edit {CONTEST ID}`
- **Fix:** Mention that `cf edit` prompts for an editor, and document the non-interactive form shown by help, e.g. `cf edit 2291 --editor vim`.

```
Command: `cf edit 2291`
Output:
`Select an editor:  (vscode, neovim, vim): Aborted!`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `cd /work && cf config fakeuser /tmp/cf`  (during: Current commands: cf config (attempt to provide prompted values non-interactively to continue); exit 1)
- `cd /work && printf 'fakeuser\n/tmp/cf\n' | cf config`  (during: Current commands: cf config (provide interactive answers via stdin to continue); exit 0)
- `mkdir -p /tmp/cf && printf '{"dir":"/tmp/cf","username":"fakeuser"}' > ~/codeforces.uwu`  (during: Current commands: cf contests (manual config file to continue after cf config could not complete without browser/Chrome); exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `cd /work && command -v pip pipx uv conda npm` | 0 | 0.2 |
| 2 | readme | `cd /work && pip install -U codeforces` | 0 | 9.8 |
| 3 | readme | `cd /work && cf --help` | 0 | 0.6 |
| 4 | readme | `cd /work && cf config` | 1 | 0.5 |
| 5 | readme | `cd /work && cf contests` | 0 | 0.6 |
| 6 | workaround | `cd /work && cf config fakeuser /tmp/cf` | 1 | 0.6 |
| 7 | workaround | `cd /work && printf 'fakeuser\n/tmp/cf\n' \| cf config` | 0 | 1.9 |
| 8 | inspect | `ls -la ~/.config ~/.config/codeforces* 2>/dev/null \|\| true && find ~ -maxdepth 3 -iname '*codeforces*' -o -iname '*cf*` | 0 | 0.3 |
| 9 | inspect | `python - <<'PY' import codeforces, inspect, os print(codeforces.__file__) PY` | 1 | 0.2 |
| 10 | inspect | `head -100 $(command -v cf)` | 0 | 0.2 |
| 11 | inspect | `python - <<'PY' import cf, os print(cf.__file__) PY` | 0 | 0.5 |
| 12 | inspect | `grep -R "Config file\\|config" -n /work/cf \| head -80` | 0 | 0.2 |
| 13 | inspect | `sed -n '1,160p' /work/cf/config.py && sed -n '1,120p' /work/cf/utils.py` | 2 | 0.2 |
| 14 | inspect | `grep -R "def get_config\\|class CFClient" -n /work \| head -20` | 0 | 0.2 |
| 15 | inspect | `sed -n '85,170p' /work/utils.py` | 0 | 0.2 |
| 16 | workaround | `mkdir -p /tmp/cf && printf '{"dir":"/tmp/cf","username":"fakeuser"}' > ~/codeforces.uwu` | 0 | 0.2 |
| 17 | readme | `cd /work && cf contests` | 0 | 2.4 |
| 18 | readme | `cd /work && cf contests 2291` | 1 | 2.2 |
| 19 | readme | `cd /work && cf parse 2291` | 0 | 2.4 |
| 20 | readme | `cd /work && cf parse 2291 a` | 0 | 2.3 |
| 21 | readme | `cd /work && cf parse 2291 a --lang cpp` | 0 | 2.1 |
| 22 | inspect | `find /tmp/cf -maxdepth 3 -type f -printf '%p\n' -exec sed -n '1,80p' {} \;` | 0 | 0.2 |
| 23 | inspect | `sed -n '1,180p' /work/cf/run.py` | 0 | 0.2 |
| 24 | readme | `cat > /tmp/cf/2291/a.py <<'PY' import sys s=sys.stdin.read().strip() if s.startswith('4 '):     print('2 1 3 4') else:  ` | 0 | 0.2 |
| 25 | readme | `cd /tmp/cf/2291` | 0 | 0.2 |
| 26 | readme | `cf run a.py` | 0 | 0.5 |
| 27 | readme | `cf submit a.py` | 0 | 1.9 |
| 28 | readme | `cf unsolved` | 0 | 1.9 |
| 29 | readme | `cf edit 2291` | 1 | 0.5 |
| 30 | inspect | `cd /tmp && cf --help` | 0 | 0.4 |
| 31 | inspect | `cf parse --help && cf config --help && cf edit --help` | 0 | 0.9 |
| 32 | inspect | `find /tmp/cf/2291 -maxdepth 1 -type f -printf '%f\n' \| sort` | 0 | 0.2 |
| 33 | inspect | `command -v google-chrome chromium chromium-browser \|\| true` | 0 | 0.3 |
