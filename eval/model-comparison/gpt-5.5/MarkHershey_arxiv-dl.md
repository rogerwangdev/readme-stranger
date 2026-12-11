# readme-stranger report: `https://github.com/MarkHershey/arxiv-dl`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.5, 19 commands)

The CLI installation with pipx worked after installing pipx, and the documented CLI examples successfully downloaded papers. The README has a notable gap for the Python API: after following the recommended pipx installation, the documented `from arxiv_dl import download_paper` import is not available in the normal Python environment.

## Findings

### 1. ❌ The README recommends installing with pipx, but the Python API example then fails in the normal Python interpreter because pipx isolates the package from the current Python environment.
- **Category:** `missing_step`  **README step:** Python API example
- **Fix:** In the Python API section, state that the API requires installing `arxiv-dl` into the Python environment that will run the code, for example `python -m pip install arxiv-dl` inside a venv. Alternatively say that the pipx install method is intended for CLI use only.

```
Command: `python /tmp/test_arxiv_dl_api.py`
Error: `ModuleNotFoundError: No module named 'arxiv_dl'`
```

### 2. ℹ️ In this non-interactive environment, the apt install command aborted because it prompts for confirmation. I had to rerun it with `-y` to continue.
- **Category:** `wrong_command`  **README step:** Installation: Debian 12+ / Ubuntu 23.04+ install pipx - sudo apt install pipx
- **Fix:** Either mention that the user should answer `Y` when prompted, or use a non-interactive command such as `sudo apt install -y pipx`.

```
Command: `sudo apt install pipx`
Key output: `Do you want to continue? [Y/n] Abort.`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `sudo apt install -y pipx`  (during: Installation: Debian 12+ / Ubuntu 23.04+ install pipx - sudo apt install pipx; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `cd /work && command -v pip pipx uv conda npm \|\| true` | 0 | 0.2 |
| 2 | readme | `sudo apt update` | 0 | 2.3 |
| 3 | readme | `sudo apt install pipx` | 1 | 1.9 |
| 4 | workaround | `sudo apt install -y pipx` | 0 | 19.1 |
| 5 | readme | `pipx ensurepath` | 0 | 0.4 |
| 6 | readme | `source ~/.bashrc` | 0 | 0.2 |
| 7 | readme | `pipx install arxiv-dl` | 0 | 29.3 |
| 8 | readme | `paper --help` | 0 | 0.5 |
| 9 | readme | `paper 1512.03385` | 0 | 0.8 |
| 10 | inspect | `ls -la ~/Downloads/ArXiv_Papers \| sed -n '1,20p'` | 0 | 0.2 |
| 11 | readme | `paper 2103.15538 https://arxiv.org/abs/1512.03385` | 0 | 1.1 |
| 12 | readme | `paper https://huggingface.co/papers` | 0 | 18.2 |
| 13 | readme | `paper 1512.03385 --download-dir ./papers --pdf-only` | 0 | 1.0 |
| 14 | inspect | `ls -la ./papers` | 0 | 0.2 |
| 15 | readme | `paper --n-threads 5 1512.03385` | 0 | 0.7 |
| 16 | readme | `cat > /tmp/test_arxiv_dl_api.py <<'PY' from arxiv_dl import download_paper  download_paper(     target="1512.03385",    ` | 0 | 0.2 |
| 17 | readme | `python /tmp/test_arxiv_dl_api.py` | 1 | 0.2 |
| 18 | inspect | `arxiv-dl --help \| head -n 5` | 0 | 0.6 |
| 19 | inspect | `getpaper --help \| head -n 5` | 0 | 0.6 |
