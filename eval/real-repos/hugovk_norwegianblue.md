# readme-stranger report: `https://github.com/hugovk/norwegianblue`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 13 commands)

I was able to follow the README’s installation and example commands successfully, but several installation paths depend on tools that were not present on the fresh machine. The command-line and programmatic examples worked once the package was installed.

## Findings

### 1. ⚠️ The README instructs to run `pipx install norwegianblue`, but `pipx` is not available on a fresh Python-only machine.
- **Category:** `missing_dependency`  **README step:** Installation -> With pipx
- **Fix:** Add a prerequisite note saying pipx must be installed first, or provide a Python-only fallback such as `python3 -m pip install pipx` before using the command.

```
Command: `pipx --version` -> `bash: line 4: pipx: command not found`
```

### 2. ⚠️ The README gives a Pixi install command, but `pixi` is not installed on the fresh machine.
- **Category:** `missing_dependency`  **README step:** Installation -> From conda-forge -> With Pixi
- **Fix:** State that Pixi must be installed separately before using `pixi add norwegianblue`, or include an installation link/step for Pixi.

```
Command: `pixi --version` -> `bash: line 4: pixi: command not found`
```

### 3. ⚠️ The README gives a conda install command, but `conda` is not installed on the fresh machine.
- **Category:** `missing_dependency`  **README step:** Installation -> From conda-forge -> With conda
- **Fix:** Mention that conda must already be installed, or add a short prerequisite section for users who do not have conda.

```
Command: `conda --version` -> `bash: line 4: conda: command not found`
```

### 4. ⚠️ The README gives a `pixi global install` command, but `pixi` is not available on the fresh machine.
- **Category:** `missing_dependency`  **README step:** Installation -> With pixi global
- **Fix:** Add a prerequisite note that Pixi is required for `pixi global`, or provide installation instructions for Pixi earlier in the README.

```
Command: `pixi global --version` -> `bash: line 4: pixi: command not found`
```

### 5. ⚠️ Following the source-install instructions literally requires cloning the repository from GitHub, even though the repo is already checked out locally in `/work` for this README test environment.
- **Category:** `other`  **README step:** Installation -> From source
- **Fix:** Consider changing the source-install example to `python3 -m pip install .` from the current checkout, or clarify that this step assumes a separate clone of the upstream repo.

```
Command used: `git clone https://github.com/hugovk/norwegianblue /tmp/norwegianblue-src && cd /tmp/norwegianblue-src && python3 -m pip install .`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `python3 -m pip install pipx && pipx --version`  (during: Installation -> With pipx; exit 0)
- `git clone https://github.com/hugovk/norwegianblue /tmp/norwegianblue-src && cd /tmp/norwegianblue-src && python3 -m pip install .`  (during: Installation -> From source; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | readme | `python3 --version && cd /work && ls -la && python3 -m pip install --upgrade norwegianblue` | 0 | 3.0 |
| 2 | inspect | `pipx --version` | 127 | 0.2 |
| 3 | workaround | `python3 -m pip install pipx && pipx --version` | 0 | 1.9 |
| 4 | inspect | `pixi --version` | 127 | 0.2 |
| 5 | inspect | `conda --version` | 127 | 0.2 |
| 6 | inspect | `pixi global --version` | 127 | 0.2 |
| 7 | workaround | `git clone https://github.com/hugovk/norwegianblue /tmp/norwegianblue-src && cd /tmp/norwegianblue-src && python3 -m pip ` | 0 | 3.5 |
| 8 | readme | `eol --help` | 0 | 0.2 |
| 9 | readme | `eol` | 0 | 0.5 |
| 10 | readme | `norwegianblue python` | 0 | 0.4 |
| 11 | readme | `eol python --md` | 0 | 0.3 |
| 12 | readme | `eol python --rst` | 0 | 0.3 |
| 13 | readme | `python3 - <<'PY' import norwegianblue print(norwegianblue.norwegianblue(product='ubuntu')) print(norwegianblue.norwegian` | 0 | 0.5 |
