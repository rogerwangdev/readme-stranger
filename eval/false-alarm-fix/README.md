# Cutting false alarms: 5 repos after the 0.1.1 changes

In the [model comparison](../model-comparison/README.md), 5 of `gpt-5.5`'s 22 findings were false
alarms. They had three causes:

1. Running independent usage examples one after another, so the second "create X" example failed
   with "X already exists" (3 findings, all on UptimeKit).
2. Reporting a full-screen terminal UI that cannot run without a real terminal (1).
3. Reporting an example the README itself says no longer works as shown (1).

Version 0.1.1 changes two things:

- **Prompt rules:** usage examples are independent demonstrations, and a failure the README
  already warns about is not a finding.
- **Review pass:** when the model's report contains an error or warning, it is sent back once
  with a checklist ("would the README author agree this is the README's fault?"). The model may
  drop or downgrade findings, not add new ones. Both versions are written to `trace.jsonl`.

## Test (2026-12-11, `gpt-5.5`)

Five repos, one run each. Two are **reruns** of the repos that produced all 5 false alarms. Three
are **new**: never run before and not used to write any rule. Every error or warning finding was
checked by hand against the repo's README. Reports are in this folder.

| Repo | | Findings | Real | Debatable | Container | False |
|---|---|---|---|---|---|---|
| abhixdd/UptimeKit-CLI | rerun | 0 | | | | |
| hugovk/pypistats | rerun | 2 | 2 | | | |
| reubano/csv2ofx | new | 5 | 3 | 1 | 1 | |
| kootenpv/cliche | new | 1 | 1 | | | |
| steambap/png-to-ico | new | 1 | | | | 1 |
| **Total** | | **9** | **6** | **1** | **1** | **1** |

Before, on 8 repos: 22 findings, 5 false. After, on these 5: 9 findings, 1 false. The five runs
cost $3.00 in total.

### The 6 real problems

| Repo | Problem |
|---|---|
| pypistats | After the README's `pypistats[pandas]` install, the chart example fails: plotting needs matplotlib, which the README doesn't mention |
| pypistats | A chart example calls `get_group(3)`, but the category values are strings, so it raises `KeyError: 3` |
| csv2ofx | The README says `csv2ofx -m yoodlee file.csv`; the mapping is called `yodlee` |
| csv2ofx | The QIF library example imports from `tabutils`, which `pip install csv2ofx` does not install and PyPI does not have; the OFX example uses `meza` |
| csv2ofx | `csv2ofx -s '-1 year' -e yesterday -q file.csv` fails: the date parser rejects `-1 year` |
| cliche | The Pydantic example needs `pydantic`, but `pip install cliche` does not install it and the README never says to |

### The rest

- **Debatable (csv2ofx):** the README calls `csvtrim` a "shipped" script, but after `pip install`
  it is not on PATH. It is in the repo's `utilz/` folder.
- **Container (csv2ofx):** the UBS mapping needs the `fr_CH` locale, which a bare Debian image
  lacks. A Swiss user's machine would have it.
- **False (png-to-ico):** the README shows `png-to-ico electron.png > app.ico` under
  "npm script:", meaning a line for `package.json`. The agent typed it into the shell.

## What this does and doesn't show

- The 4 false alarms on UptimeKit and the 1 on pypistats did not come back. UptimeKit now ends as
  "works" with two info notes.
- The prompt rules did most of the work. The review pass ran on 3 of the 5 runs and changed one
  finding (a warning on png-to-ico became info). On UptimeKit the false alarms never appeared, so
  there was nothing to review.
- One finding from the earlier UptimeKit run that looked real (`upkit edit` flags failing
  validation) was not reported this time. We did not check whether the agent skipped that example
  or the new rules suppressed it.
- **The sample is small:** 9 findings, 3 new repos, one run each. Expect the false-alarm rate to
  move on other repos.
- In the csv2ofx run the model called `finish` on its last allowed turn, so the review was
  skipped. That is fixed (two turns are now reserved for the review) and covered by a unit test,
  but not re-run against the model.
- The 12-case synthetic eval was re-run afterwards on 0.1.1: 8/8 broken READMEs caught and 4/4
  correct ones passed. The review pass ran on all 8 broken cases and kept every finding.
