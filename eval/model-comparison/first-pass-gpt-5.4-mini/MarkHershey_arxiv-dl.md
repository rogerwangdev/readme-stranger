# readme-stranger report: `https://github.com/MarkHershey/arxiv-dl`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 8 commands)

The README’s install and quickstart commands mostly worked, and the documented download examples produced the expected PDFs. However, the first installation path is incomplete on this machine because `pipx` is not available, so I had to use the virtualenv/pip fallback path instead.

## Findings

### 1. ⚠️ The primary install command assumes `pipx` is already installed, but on a fresh Linux machine it was not available, so the documented first step could not be executed as written.
- **Category:** `missing_dependency`  **README step:** Installation: pipx install arxiv-dl
- **Fix:** Add an upfront prerequisite note for Linux that `pipx` must be installed first, or reorder the installation section to present the virtualenv/pip method as the default when `pipx` is missing.

```
Command: `cd /work && pipx install arxiv-dl`
Error: `bash: line 5: pipx: command not found`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `cd /work && python3 -m venv .venv && source .venv/bin/activate && python -m pip install --upgrade arxiv-dl`  (during: Installation: pipx unavailable, use venv pip install; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python3 --version && cd /work && ls -la && sed -n '1,220p' README.md` | 0 | 0.2 |
| 2 | readme | `cd /work && pipx install arxiv-dl` | 127 | 0.2 |
| 3 | workaround | `cd /work && python3 -m venv .venv && source .venv/bin/activate && python -m pip install --upgrade arxiv-dl` | 0 | 24.6 |
| 4 | readme | `cd /work && source .venv/bin/activate && paper --help` | 0 | 0.9 |
| 5 | readme | `cd /work && source .venv/bin/activate && paper 1512.03385 --pdf-only --download-dir /tmp/arxivdl-test` | 0 | 1.3 |
| 6 | readme | `cd /work && source .venv/bin/activate && paper 2103.15538 https://arxiv.org/abs/1512.03385 --pdf-only --download-dir /tm` | 0 | 1.8 |
| 7 | readme | `cd /work && source .venv/bin/activate && paper https://huggingface.co/papers --pdf-only --download-dir /tmp/arxivdl-hf` | 0 | 20.6 |
| 8 | readme | `cd /work && source .venv/bin/activate && paper 1512.03385 --download-dir ./papers --pdf-only` | 0 | 0.9 |
