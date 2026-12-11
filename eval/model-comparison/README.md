# Which model? gpt-5.4-mini vs gpt-5.5 on 8 new repos

After tuning the prompt on the [first 8 repos](../real-repos/README.md), we tested on **8 repos we
had not used before**: 7 Python CLIs and 1 Node CLI, 21–278 stars, none needing API keys or accounts.

On the first pass with `gpt-5.4-mini`, **0 of 12 findings were real**. The tuning had not
generalised. We fixed what that pass exposed:
- **Sandbox:** keep `.git` after cloning, provide `sudo`, let `apt install` run without a prompt.
- **Prompt:** pick an install method that works with tools already present, follow the README's
  own "if X is not installed" instructions, and treat common tools like uv and pipx as info only.

Then we ran both models on the same 8 repos with the same code (2026-12-10). These reports are
in [`gpt-5.4-mini/`](gpt-5.4-mini/) and [`gpt-5.5/`](gpt-5.5/).

**Caveat:** these 8 repos also shaped the fixes above, so they are no longer a clean held-out set.
The model comparison is still fair, because both models ran the identical code.

## Result

Every error or warning finding was checked by hand against the repo's README, code and package:

| | gpt-5.4-mini | gpt-5.5 |
|---|---|---|
| Findings (error + warning) | 7 | 22 |
| ✅ Confirmed real README problem | **0** | **6** |
| 🔎 Likely real, not fully verified | 0 | 5 |
| ⚖️ Debatable | 0 | 2 |
| 🐳 Caused by the container | 0 | 4 (2 since fixed) |
| ❌ False alarm | 7 | 5 |
| Commands run per repo | 6–12 | 18–39 |
| Input tokens per run (avg) | ~88k | ~396k |
| Output tokens per run (avg) | ~0.8k | ~5.7k |
| Wall time per run | 12–67 s | 87–191 s |

`gpt-5.4-mini` mostly went through the motions. It reported live download counts as
"outdated docs", flagged a full-screen UI that cannot run without a terminal, and dropped the
`< paths.txt` from a README command before calling it broken. `gpt-5.5` read further, ran more of
the documented examples, and found real gaps. It costs about 4.5× the input tokens per run, at a
higher per-token price. **`gpt-5.5` is now the default**; `--model gpt-5.4-mini` is still there
for cheap runs.

## The 6 confirmed problems (all found by gpt-5.5)

| Repo | Problem |
|---|---|
| pappasam/toml-sort | The formatted-output example shows `ports = [ 8001, 8001, 8002 ]`; the current release prints `[8001, 8001, 8002]` |
| sashacmc/photo-importer | The Linux web-UI steps say "open `http://<hostname>:8080`" but never say to start `photo-importer-server` first (the Windows section does) |
| hugovk/pypistats | After the README's `pypistats[pandas]` install, the chart example fails: plotting needs matplotlib, which the README doesn't mention |
| luisgonzaleznf/renfe-cli | The pipe example uses `jq`, which the README never lists |
| bitranox/igittigitt | The command table presents `config-deploy` as runnable as-is; it requires `--target` |
| bitranox/igittigitt | Same for `config-generate-examples`, which requires a destination directory |

**Likely real, not fully verified (gpt-5.5):**
- pypistats: a chart example indexes with `3` where the data has `"3"`.
- photo-importer: the installed server looks for its web assets in the wrong place.
- UptimeKit: the documented `upkit edit <name> -g ...` fails validation.
- codeforces-cli: `--lang` needs an undocumented template file, and the tool crashes on an ongoing contest.

## What gpt-5.5 still gets wrong

| Finding | Why it's wrong |
|---|---|
| UptimeKit: 3 × "examples reuse the same monitor name" | It ran independent examples one after another, as if they were one script |
| UptimeKit: dashboard fails without a terminal | A full-screen UI needs a real terminal; this should be info only |
| pypistats: historical 2019 examples fail | The README itself says data only covers the last 180 days |

Container-caused findings: apt asking "Do you want to continue?" and missing package lists. Both are
fixed in the sandbox now. A tool's executable in `~/.local/bin` not on PATH, and a delete command
that asks for confirmation, are still open.
