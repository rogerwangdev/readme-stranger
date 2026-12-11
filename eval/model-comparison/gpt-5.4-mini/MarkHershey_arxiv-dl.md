# readme-stranger report: `https://github.com/MarkHershey/arxiv-dl`

**Verdict: ✅ works**  (model: gpt-5.4-mini, 9 commands)

I followed the README from installation through the usage examples, and the commands worked as documented on this machine. The only extra step needed was installing pipx because it was not already on PATH; after that, `paper --help` and all example downloads completed successfully.

## Findings

### 1. ℹ️ The README assumes `pipx` is already available, but on this fresh machine it was not on PATH, so the documented `pipx install arxiv-dl` command could not be run until pipx was installed separately.
- **Category:** `missing_system_tool`  **README step:** Installation: pipx install arxiv-dl
- **Fix:** Add an explicit prerequisite note or bootstrap step for systems without pipx, such as `python -m pip install --user pipx` followed by `python -m pipx ensurepath`, before the `pipx install arxiv-dl` command.

```
Command: `pipx install arxiv-dl`
Error: `bash: line 5: pipx: command not found`
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `cd /work && command -v pip pipx uv conda npm && python --version && ls -la && sed -n '1,220p' README.md` | 0 | 0.2 |
| 2 | readme | `cd /work && pipx install arxiv-dl` | 127 | 0.2 |
| 3 | readme | `python -m pip install --user pipx && python -m pipx ensurepath` | 0 | 3.5 |
| 4 | readme | `source ~/.bashrc && command -v pipx && pipx install arxiv-dl` | 0 | 25.5 |
| 5 | readme | `paper --help` | 0 | 0.6 |
| 6 | readme | `paper 1512.03385` | 0 | 1.1 |
| 7 | readme | `paper 2103.15538 https://arxiv.org/abs/1512.03385` | 0 | 1.2 |
| 8 | readme | `paper https://huggingface.co/papers` | 0 | 18.6 |
| 9 | readme | `paper 1512.03385 --download-dir ./papers --pdf-only` | 0 | 1.3 |
