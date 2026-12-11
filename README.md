# readme-stranger

Your README works on your machine, because your machine already has everything installed.
**readme-stranger** is an AI agent that plays a newcomer. It reads only your README, follows it
step by step inside a fresh Docker container, and tells you exactly where a stranger gets stuck.

```text
$ readme-stranger ./csvsum
  [readme    ] $ pip install -r requirements.txt
  [readme    ] $ export CSVSUM_CURRENCY=USD
  [readme    ] $ python -m csvsum data/sales.csv
  [workaround] $ pip install tabulate
  ...

Verdict: ⚠️ works_with_gaps

1. ❌ The documented command fails with `ModuleNotFoundError: No module named 'tabulate'`
   after following the setup steps exactly: `tabulate` is imported but not in requirements.txt.
   Category: missing_dependency   README step: Usage: `python -m csvsum data/sales.csv`
   Fix: Add `tabulate` to `requirements.txt`.

Commands the README did not give:
- `pip install tabulate`
```

The agent does not just read the README and guess. It runs every command and reports problems it
actually hit. Any command it had to invent to get past a gap (installing an unlisted package,
reordering steps, fixing a path) is listed separately, so a silent workaround never shows up as "works".

## Requirements

- Python 3.10 or newer
- Docker, installed and running (`docker info` should succeed)
- An OpenAI API key. The key stays on your machine and is never passed into the container.

**Cost:** runs use `gpt-5.5` by default and take 2–3 minutes per repo. In our runs that came to
**about $0.25–$0.80 per repo, around $0.60 on average** (December 2026 prices; most input tokens
hit the prompt cache). Bigger READMEs with more examples cost more. `--model gpt-5.4-mini` is much
cheaper but finds far less; see the [model comparison](eval/model-comparison/README.md).

## Install

```bash
pipx install readme-stranger
```

Or with plain pip: `pip install readme-stranger`.

## Usage

```bash
export OPENAI_API_KEY=sk-...
readme-stranger https://github.com/you/your-project
```

The target can be a git URL or a local folder:

```bash
readme-stranger .
```

For a local git repo it copies your working tree (uncommitted README edits included), but leaves
out gitignored files, `.git`, virtualenvs and every `.env` file. That matches what a stranger
would get from a fresh clone.

The report is printed and saved to `readme-stranger-report/report.md`. The full trace of every
model response and command is saved to `readme-stranger-report/trace.jsonl`.

**Exit codes:** `0` means works as written, `1` means gaps or broken, `2` means the run could not
finish (no Docker, no key, no README, or out of steps). So you can drop it into CI.

### Options

| Option | Default | |
|---|---|---|
| `--image` | `python:3.12-bookworm` | Docker image for the clean machine. Pick one that matches what your users start from, e.g. `node:22`, `ubuntu:24.04`. |
| `--model` | `gpt-5.5` | Any OpenAI Responses model; also set via `READMESTRANGER_MODEL`. |
| `--max-steps` | `40` | Max model turns before giving up. |
| `--out` | `readme-stranger-report` | Where `report.md` and `trace.jsonl` go. |

## What it reports

Each finding has a category, the README step it happened in, the evidence (command plus key
error lines) and a concrete fix:

| Category | Example |
|---|---|
| `missing_step` | No install step before the first run command |
| `missing_dependency` | Package imported but absent from `requirements.txt` |
| `missing_env_var` | Program needs `FOO_TOKEN`, README never mentions it |
| `missing_system_tool` | Needs `jq` / `ffmpeg` / `make`, README doesn't say so |
| `wrong_command` | Command or path in the README doesn't exist |
| `wrong_order` | A step only works after a later section |
| `version_requirement` | Needs a newer Python/Node than stated |
| `needs_secret` | Needs a real API key (informational: the agent uses a fake one and goes as far as it can) |

## Does it work? The eval

`eval/` has a tiny working project (`eval/fixture`) plus 12 cases in `eval/cases.json`.
Eight cases break the README in a known way, and four are correct READMEs that must come back
clean: one plain, one with a virtualenv, one offering alternative install methods, and one with
a placeholder file name.

**Synthetic eval, version 0.1.1, default model `gpt-5.5` (one trial, December 2026):**
8/8 broken READMEs caught with the right category, and 4/4 correct READMEs passed with no false
alarm. The earlier prompt with `gpt-5.4-mini` scored 8/8 and 3/4 in two trials. These cases are
small and were written by us, so treat them as a regression check, not proof.

**On real repos (the more honest test).** Every finding below was checked by hand:

1. [First 8 repos](eval/real-repos/README.md) with `gpt-5.4-mini`. The first version found 6 real
   README problems and raised 15 false alarms. After turning the false-alarm patterns into rules,
   it raised 5 false alarms but found only 3 real problems.
2. [8 new repos](eval/model-comparison/README.md), to check whether that tuning generalised. It
   did not: `gpt-5.4-mini` found **0** real problems. After fixing the sandbox and prompt, we ran
   both models on the same 8 repos:
   - `gpt-5.4-mini`: 0 real problems, 7 false alarms
   - `gpt-5.5`: **6 confirmed real problems** plus 5 likely ones, with 5 false alarms, at about 4.5× the tokens

   That is why `gpt-5.5` is the default.
3. [False-alarm fixes](eval/false-alarm-fix/README.md) in 0.1.1: two prompt rules and a review
   pass, where the model re-checks its own findings before reporting. On 2 reruns plus 3 new
   repos, `gpt-5.5` reported 9 findings: **6 real**, 1 false alarm, 2 debatable or caused by the
   container. The 5 earlier false alarms did not come back.

Every test we ran, with results and raw reports, is listed in [TESTING.md](TESTING.md).

Run it yourself (a few minutes, cases run in parallel). This needs [uv](https://docs.astral.sh/uv/getting-started/installation/) as well as Docker:

```bash
git clone https://github.com/rogerwangdev/readme-stranger
cd readme-stranger
uv sync
export OPENAI_API_KEY=sk-...
uv run python eval/run_eval.py
```

## Limits

- **Linux containers only.** It can't test macOS- or Windows-specific instructions.
- **No real secrets.** Steps that need a real API key or account are reported as `needs_secret`,
  and anything behind them is not tested.
- **GUI and browser steps** ("open http://localhost:3000 and click…") are checked with `curl` at best.
- **It is an LLM, so expect some false alarms.** In our last check, 1 of 9 `gpt-5.5` findings was
  wrong (5 of 22 before version 0.1.1). The sample is small, so expect that rate to move.
  Results also vary between runs. Treat findings as leads to check, not verdicts: each one quotes the command and
  error, and `trace.jsonl` shows everything it ran.
- Commands run inside the container with network access, as root. Only point it at repos you'd be
  willing to clone and run yourself.

## Development

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) first, then:

```bash
uv sync
uv run pytest                                  # unit tests, no Docker or API key needed
uv run readme-stranger eval/fixture            # one real run
```

Feedback and bug reports are welcome. Open an issue, ideally with your `report.md`.

## License

MIT
