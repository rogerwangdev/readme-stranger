# readme-stranger report: `https://github.com/hugovk/pypistats`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 12 commands)

The README’s documented commands run successfully after a small installation workaround, but the literal source-install step fails in this checkout because setuptools-scm cannot detect a version from VCS metadata. The CLI help and usage commands work as shown; the example data outputs differ because they come from live PyPI Stats data, which is expected.

## Findings

### 1. ❌ The documented source install fails in this checkout unless an environment variable is set first.
- **Category:** `missing_env_var`  **README step:** Installation from source: `python3 -m pip install .`
- **Fix:** Document that source installs require VCS metadata, or add a fallback versioning setup for non-git/source checkouts. If this repository is commonly used from exported archives, mention `SETUPTOOLS_SCM_PRETEND_VERSION` as a workaround.

```
Command: `python3 -m pip install .`
Error: `LookupError: Error getting the version from source \`vcs\`: setuptools-scm was unable to detect version for /work.`
```

### 2. ℹ️ A workaround was needed to complete installation because the package build required a pretend version value.
- **Category:** `needs_secret`  **README step:** Installation from source workaround
- **Fix:** If this environment is expected to install from a checkout without git metadata, add the necessary versioning instructions to the README or packaging config.

```
Command: `SETUPTOOLS_SCM_PRETEND_VERSION=0.0.0 python3 -m pip install .`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `python3 -m pip install -e .`  (during: Workaround for source install failure; exit 1)
- `SETUPTOOLS_SCM_PRETEND_VERSION=0.0.0 python3 -m pip install .`  (during: Workaround for source install failure; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python3 --version && python3 -m pip --version` | 0 | 0.9 |
| 2 | readme | `python3 -m pip install .` | 1 | 3.7 |
| 3 | inspect | `git status --short && ls -la .git \| head` | 128 | 0.3 |
| 4 | inspect | `find /work -maxdepth 2 -name .git -type d -print && ls -la /work/.git \| head` | 0 | 0.2 |
| 5 | workaround | `python3 -m pip install -e .` | 1 | 3.7 |
| 6 | workaround | `SETUPTOOLS_SCM_PRETEND_VERSION=0.0.0 python3 -m pip install .` | 0 | 3.6 |
| 7 | readme | `pypistats --help` | 0 | 0.3 |
| 8 | readme | `pypistats recent --help` | 0 | 0.3 |
| 9 | readme | `pypistats recent pillow` | 0 | 0.5 |
| 10 | readme | `pypistats python_minor --help` | 0 | 0.3 |
| 11 | readme | `pypistats python_minor pillow --last-month` | 0 | 0.6 |
| 12 | readme | `pypistats recent .` | 0 | 0.6 |
