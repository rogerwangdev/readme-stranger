# Testing log

Everything we ran to check that readme-stranger works, in order, with the results and where the
raw records are. All of it was run by the author, December 7–11, 2026. Findings on real repos were
each checked by hand against the repo's README, code and released package.

Short version:

| | Result |
|---|---|
| Unit tests | 18 pass, no Docker or API key needed |
| Synthetic eval, `gpt-5.5` | 8/8 broken READMEs caught, 4/4 correct READMEs passed (one trial each on 0.1.0 and 0.1.1) |
| Real repos tested | 20 different repos, 47 run reports kept in this repo |
| Real README problems found and confirmed by hand | 6 in round 1, 6 in round 3, 6 in round 4 (1 of those repeats round 3) |
| False alarms, `gpt-5.5` | 5 of 22 findings in round 3; 1 of 9 in round 4 |

## 1. Unit tests

`uv run pytest` runs 18 tests in under a second. They cover the verdict rules, report rendering,
output truncation, what gets copied into the sandbox (secrets and virtualenvs are left out, `.git`
is kept), placeholder detection, temp-folder cleanup with read-only files, and the review pass
(using a fake model client).

## 2. Synthetic eval: 12 READMEs with known answers

`eval/fixture` is a small working project. `eval/cases.json` holds 8 READMEs broken in a known
way and 4 correct ones. `eval/run_eval.py` scores whether each broken one is caught with the
right category and each correct one passes with no error or warning.

| Version | Model | Broken caught | Correct passed | Record |
|---|---|---|---|---|
| First prompt (10 cases) | gpt-5.4-mini | 8/8 | 2/2 | [trial](eval/trials/2026-12-prompt-v1-gpt-5.4-mini-trial1.json) |
| Second prompt | gpt-5.4-mini | 8/8, 8/8 | 3/4, 3/4 | [1](eval/trials/2026-12-prompt-v2-gpt-5.4-mini-trial1.json), [2](eval/trials/2026-12-prompt-v2-gpt-5.4-mini-trial2.json) |
| Third prompt | gpt-5.4-mini | 8/8, 8/8 | 3/4, 3/4 | [1](eval/trials/2026-12-prompt-v3-gpt-5.4-mini-trial1.json), [2](eval/trials/2026-12-prompt-v3-gpt-5.4-mini-trial2.json) |
| 0.1.0 | gpt-5.4-mini | 8/8 | 4/4 | not kept |
| 0.1.0 | gpt-5.5 | 8/8 | 4/4 | [trial](eval/trials/2026-12-10-gpt-5.5-trial1.json) |
| 0.1.1 (review pass) | gpt-5.5 | 8/8 | 4/4 | [trial](eval/trials/2026-12-11-v0.1.1-gpt-5.5-trial1.json) |

The one repeated failure in the middle rows is `clean_placeholder`: the model counted "create a
sample file to stand in for `path/to/your-sales.csv`" as a workaround.

In the 0.1.1 trial the review pass ran on all 8 broken cases and kept every finding unchanged,
so it did not delete real problems here. The 4 correct cases had nothing to review.

These cases are small and we wrote them ourselves. They are a regression check, not evidence that
the tool works on real projects. That is what the next four rounds are for.

## 3. Real repos

| Round | Date | Repos | Model | Findings | Real | False | Write-up |
|---|---|---|---|---|---|---|---|
| 1a. First prompt | Dec 7 | 8 | gpt-5.4-mini | 23 | 6 | 15 | [real-repos](eval/real-repos/README.md) |
| 1b. Same repos after new rules | Dec 7 | same 8 | gpt-5.4-mini | 8 | 3 | 5 | [real-repos](eval/real-repos/README.md) |
| 2. Held-out check | Dec 10 | 8 new | gpt-5.4-mini | 12 | 0 | 10 | [reports](eval/model-comparison/first-pass-gpt-5.4-mini/) |
| 3. After sandbox + prompt fixes | Dec 10 | same 8 | gpt-5.4-mini | 7 | 0 | 7 | [model-comparison](eval/model-comparison/README.md) |
| 3. Same code, stronger model | Dec 10 | same 8 | gpt-5.5 | 22 | 6 (+5 likely) | 5 | [model-comparison](eval/model-comparison/README.md) |
| 4. After false-alarm fixes (0.1.1) | Dec 11 | 2 reruns + 3 new | gpt-5.5 | 9 | 6 | 1 | [false-alarm-fix](eval/false-alarm-fix/README.md) |

"Findings" counts errors and warnings only. The findings that are neither real nor false were
caused by the container or are debatable; each write-up lists them.

What each round taught us:

1. **Round 1:** the first version found real problems but buried them in false alarms: trying
   every alternative install method, flagging colour codes, running placeholder file names
   literally. Turning those into rules cut the false alarms but also lost half the real findings.
2. **Round 2:** on 8 repos it had never seen, the tuned version found nothing real. Two of the
   12 findings were debatable and the rest were wrong. Several came from the sandbox, not the
   model: the clone had no `.git`, there was no `sudo`, and `apt install` stopped at a prompt.
3. **Round 3:** with the sandbox fixed, `gpt-5.4-mini` still found nothing real, and `gpt-5.5`
   found 6 confirmed problems on the same repos. The default model changed to `gpt-5.5`.
4. **Round 4:** the remaining false alarms had three causes. Two prompt rules and a review pass
   removed them on the two repos where they occurred, and 3 new repos produced 4 more real
   problems and 1 false alarm.

**Limits of this evidence:** each repo was run once per round; LLM results vary between runs. The
round-3 repos helped shape the round-3 fixes, so only round 2 and the 3 new repos of round 4 are
truly held out. The samples are small.

## 4. Error handling and cleanup (Dec 10, by hand)

Each of these was triggered on purpose. All give a one-line message and exit code 2, with no
traceback:

- folder with no README; path that does not exist; repo URL that does not exist
- `OPENAI_API_KEY` not set; key set but rejected by OpenAI
- Docker not running; image that does not exist; image without bash (alpine)

Also checked:

- Interrupting a run (Ctrl+C) removes the container.
- No container is left after any run (`docker ps -a` after every batch above).
- No temp folder is left after a run. This found a real bug on Windows: git's read-only files
  made cleanup fail silently and 44 folders had piled up. Fixed in 0.1.0.
- `.env` files never enter the container (unit test) and are not in the published package
  (checked the wheel and the sdist).

## 5. Install and "works for a stranger" checks

| Check | Result |
|---|---|
| Built wheel, fresh Python 3.11 venv, run on hugovk/norwegianblue from an unrelated folder | works, exit 0 |
| Same, run on sashacmc/photo-importer with `gpt-5.5` (uses `sudo apt install`) | found the missing "start the server" step again |
| `pip install readme-stranger` from PyPI in a fresh venv, 0.1.0 | installs, `--version` correct, clear message without a key |
| `readme-stranger==0.1.1` installed from PyPI in a fresh Python 3.11 venv, full run on `eval/fixture` with `gpt-5.5` (Dec 11) | works, exit 0, 6 commands, $0.05; no container or temp folder left |
| Node project in a `node:22` image ([wikit](eval/other-runs/KorySchneider_wikit-node22.md)) | works; a browser flag reported as info |
| The tool on [its own README](eval/other-runs/readme-stranger-own-readme.md), before release | failed at `pip install readme-stranger` (not published yet) and showed we never said how to install uv; both fixed |

The tool cannot fully test its own README: it needs Docker, and there is no Docker inside the
test container.

## 6. Cost (measured from the traces)

With `gpt-5.5`: $0.24–$0.78 per repo, about $0.60 on average over 13 runs. The 12-case eval costs
about $0.85. In the round-3 runs, 82–91% of input tokens were served from the prompt cache.

## Not tested

- Nobody other than the author has run it yet.
- macOS or Linux as the host machine (all runs were from Windows 11 with Docker Desktop).
- Repos that need real API keys, accounts, a GPU or a GUI.
- Large projects with long builds, and languages other than Python and Node.
