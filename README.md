# readme-stranger

[![PyPI](https://img.shields.io/pypi/v/readme-stranger)](https://pypi.org/project/readme-stranger/)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/rogerwangdev/readme-stranger/blob/main/LICENSE)

**An AI agent that follows your README on a clean machine and tells you where a stranger gets stuck.**

Your README works on your machine, because your machine already has everything installed.
readme-stranger plays a newcomer. It reads only your README, runs it step by step inside a fresh
Docker container, and reports every place where a step failed or something was missing.

```bash
pipx install readme-stranger
readme-stranger https://github.com/you/your-project
```

| | |
|---|---|
| **Install from** | [PyPI: readme-stranger](https://pypi.org/project/readme-stranger/) |
| **Source and issues** | [github.com/rogerwangdev/readme-stranger](https://github.com/rogerwangdev/readme-stranger) |
| **Every test we ran** | [TESTING.md](https://github.com/rogerwangdev/readme-stranger/blob/main/TESTING.md) |
| **Launch and feedback** | [LAUNCH.md](https://github.com/rogerwangdev/readme-stranger/blob/main/LAUNCH.md) |
| **License** | MIT |

## What a run looks like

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

The agent does not read the README and guess. It runs every command and reports problems it
actually hit. Any command it had to invent to get past a gap (installing an unlisted package,
reordering steps, fixing a path) is listed separately, so a silent workaround never shows up as
"works".

## What it has found on real projects

We ran it on 20 small open-source projects and checked every finding by hand. **17 turned out to
be real README problems.** A few of them:

| Project | What a stranger would hit |
|---|---|
| reubano/csv2ofx | The README says `csv2ofx -m yoodlee`; the option is spelled `yodlee` |
| hasinhayder/bookmark.py | The clone URL creates a folder `bookomark.py`, and the next line is `cd bookmark.py` |
| AlTosterino/ADR-py | The README documents `adr list`; the released package has no `list` command |
| sashacmc/photo-importer | The Linux steps say "open port 8080" but never say to start the server |
| luisgonzaleznf/renfe-cli | An example pipes into `jq`, which the README never lists |
| hugovk/pypistats | The chart example needs matplotlib, which the documented install doesn't include |

The full list, with the false alarms too, is in [TESTING.md](https://github.com/rogerwangdev/readme-stranger/blob/main/TESTING.md).

## How it works

1. **Copy.** Your repo is cloned or copied into a temp folder. `.env` files, virtualenvs and
   gitignored files are left out, so the agent gets what a fresh clone would give.
2. **Clean machine.** A new Docker container starts from a plain image (`python:3.12-bookworm`
   by default) with the repo in `/work`.
3. **Follow the README.** The model sees the README and nothing else. It runs each command
   through one tool, and must label it: from the README, just looking around, or a workaround.
4. **Review.** Before reporting, the model re-checks each finding against the evidence and drops
   the ones a README author would not accept.
5. **Report.** You get a verdict, the findings and a full trace. The container is removed.

The verdict is checked in code, not left to the model: a run that needed any workaround can never
be reported as "works".

## Requirements

- Python 3.10 or newer
- Docker, installed and running (`docker info` should succeed)
- An OpenAI API key. It stays on your machine and is never passed into the container.

**Cost:** runs use `gpt-5.5` by default and take 2–3 minutes per repo. In our runs that came to
**about $0.25–$0.80 per repo, around $0.60 on average** (December 2026 prices; most input tokens
hit the prompt cache). Bigger READMEs with more examples cost more. `--model gpt-5.4-mini` is much
cheaper but finds far less; see the
[model comparison](https://github.com/rogerwangdev/readme-stranger/blob/main/eval/model-comparison/README.md).

## Install

```bash
pipx install readme-stranger
```

Or with plain pip: `pip install readme-stranger`.

## Usage

Set your key, then point it at a git URL or a local folder:

```bash
export OPENAI_API_KEY=sk-...          # PowerShell: $env:OPENAI_API_KEY = "sk-..."
readme-stranger https://github.com/you/your-project
readme-stranger .
```

For a local git repo it copies your working tree, so README edits you have not committed yet are
tested too.

The report is printed and saved to `readme-stranger-report/report.md`. Every model response and
command is saved to `readme-stranger-report/trace.jsonl`.

**Exit codes:** `0` means works as written, `1` means gaps or broken, `2` means the run could not
finish (no Docker, no key, no README, or out of steps). So you can use it in CI.

### Options

| Option | Default | |
|---|---|---|
| `--image` | `python:3.12-bookworm` | Docker image for the clean machine. Pick one that matches what your users start from, e.g. `node:22` or `ubuntu:24.04`. It needs bash. |
| `--model` | `gpt-5.5` | Any OpenAI Responses model; also set via `READMESTRANGER_MODEL`. |
| `--max-steps` | `40` | Max model turns before giving up. |
| `--out` | `readme-stranger-report` | Where `report.md` and `trace.jsonl` go. |

## What it reports

Each finding has a category, the README step it happened in, the evidence (the command plus the
key error lines) and a concrete fix:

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

## Does it work? The evidence

| Test | Result |
|---|---|
| Unit tests | 18 pass, no Docker or API key needed |
| Synthetic eval: 12 READMEs with known answers (`gpt-5.5`, version 0.1.1, one trial) | 8/8 broken READMEs caught with the right category; 4/4 correct READMEs passed |
| Real repos, latest check (`gpt-5.5`, 5 repos) | 9 findings: **6 real**, 1 false alarm, 2 debatable or caused by the container |

The synthetic cases are small and we wrote them ourselves, so they are a regression check. The
real-repo rounds are the honest test, and they did not all go well:

1. [First 8 repos](https://github.com/rogerwangdev/readme-stranger/blob/main/eval/real-repos/README.md)
   with `gpt-5.4-mini`. The first version found 6 real problems and raised 15 false alarms. New
   rules cut the false alarms to 5, but it then found only 3 real problems.
2. [8 new repos](https://github.com/rogerwangdev/readme-stranger/blob/main/eval/model-comparison/README.md),
   to check whether that tuning generalised. It did not: `gpt-5.4-mini` found **0** real
   problems. After fixing the sandbox, `gpt-5.5` found **6 confirmed real problems** on the same
   repos, with 5 false alarms. That is why `gpt-5.5` is the default.
3. [False-alarm fixes](https://github.com/rogerwangdev/readme-stranger/blob/main/eval/false-alarm-fix/README.md)
   in 0.1.1: two prompt rules and the review step. On 2 reruns plus 3 new repos, the 5 earlier
   false alarms did not come back, and 1 of 9 findings was wrong.

To run the synthetic eval yourself, install [uv](https://docs.astral.sh/uv/getting-started/installation/),
then (a few minutes, about $1 with `gpt-5.5`):

```bash
git clone https://github.com/rogerwangdev/readme-stranger
cd readme-stranger
uv sync
export OPENAI_API_KEY=sk-...
uv run python eval/run_eval.py
```

## What's in this repo

| Path | |
|---|---|
| `src/readme_stranger/` | The tool: `cli.py`, `sandbox.py` (Docker), `agent.py` (prompt and loop), `report.py` |
| `tests/` | Unit tests |
| `eval/fixture`, `eval/cases.json`, `eval/run_eval.py` | The synthetic eval |
| `eval/real-repos`, `eval/model-comparison`, `eval/false-alarm-fix` | Reports from every real-repo run, with a hand-checked write-up for each round |
| `eval/trials`, `eval/other-runs` | Scores from each eval trial, and a few one-off runs |
| [TESTING.md](https://github.com/rogerwangdev/readme-stranger/blob/main/TESTING.md) | The full testing log, including what has not been tested |

## Limits

- **Linux containers only.** It can't test macOS- or Windows-specific instructions.
- **No real secrets.** Steps that need a real API key or account are reported as `needs_secret`,
  and anything behind them is not tested.
- **GUI and browser steps** ("open http://localhost:3000 and click…") are checked with `curl` at best.
- **It is an LLM, so expect some false alarms.** In our last check, 1 of 9 `gpt-5.5` findings was
  wrong (5 of 22 before version 0.1.1). The sample is small, so expect that rate to move, and
  results vary between runs. Treat findings as leads to check, not verdicts: each one quotes the
  command and error, and `trace.jsonl` shows everything it ran.
- Commands run inside the container with network access, as root. Only point it at repos you'd be
  willing to clone and run yourself.

## Development

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) first, then:

```bash
uv sync
uv run pytest                                  # unit tests, no Docker or API key needed
uv run readme-stranger eval/fixture            # one real run
```

## Feedback

Bug reports and "it got this wrong on my repo" reports are both welcome.
[Open an issue](https://github.com/rogerwangdev/readme-stranger/issues), ideally with your
`report.md` attached.

## License

MIT
