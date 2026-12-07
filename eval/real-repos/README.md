# readme-stranger on 8 real repos

These are 8 small, active Python CLI projects on GitHub (21–243 stars). We picked ones that need no API
keys, accounts, GPU or GUI. Each run used `gpt-5.4-mini`, and every finding was checked by hand
against the repo's real README, code and PyPI release (2026-12-07).

- **Real:** the README really is wrong or incomplete.
- **Env:** the result comes from the test container (no TTY, no editor), not from the README.
- **False:** the agent was wrong.

There are two rounds. **Before** is the first prompt. **After** is the version with the changes
described below. Reports are in [`before/`](before/) and [`after/`](after/).

| Repo | Before: real / env / false | After: real / env / false |
|---|---|---|
| eriknyquist/duckargs | 0 / 0 / 0 | 0 / 0 / 1 |
| hasinhayder/bookmark.py | 2 / 0 / 0 | 1 / 0 / 0 |
| AlTosterino/ADR-py | 1 / 0 / 1 | 1 / 0 / 0 |
| bloombar/gitlogstats | 1 / 0 / 1 | 1 / 0 / 0 |
| dribnif/tt | 1 / 2 / 0 | 0 / 1 / 0 |
| deeplook/sparklines | 1 / 0 / 5 | 0 / 0 / 2 |
| zazuum/xlsxgrep | 0 / 0 / 3 | 0 / 0 / 2 |
| hugovk/norwegianblue | 0 / 0 / 5 | 0 / 0 / 0 |
| **Total findings** | **23: 6 real, 2 env, 15 false** | **8: 3 real, 1 env, 5 false** |

**Honest summary:** false alarms dropped from 15 to 5, and the share of findings that are real
rose from 26% to 38%. But the new version also caught fewer real problems (3 instead of 6). This
is the classic precision/recall trade-off, and it is not solved yet.

## The real README problems found

| Repo | Problem | Before | After |
|---|---|---|---|
| bookmark.py | Quick Start says to run `bookmark`, but `setup.sh` only puts `bookmark.py` on PATH, so `bookmark` is "command not found" | found* | found |
| bookmark.py | Clone URL is `.../bookomark.py.git` (creates `bookomark.py/`), next line is `cd bookmark.py` | found | missed |
| ADR-py | README documents `adr list`, but `pip install adr` (0.5.0) has no `list` command | found | found |
| gitlogstats | Example `repos.txt` lists a deleted repo, so `gitlogstats -rf repos.txt` fails | found | found |
| sparklines | First Python example shows `▁▃▅▆█ ▅▃▁`, but the current release prints `▁▃▄▆█ ▄▃▁` | found | missed |
| tt | Example `SHEET_FILE=/home/johnson/...` fails unless the folder exists (minor; now treated as a placeholder by design) | found | not reported |

\* In the first write-up we marked this finding as a container artifact. On a closer look at
`setup.sh` it is a real bug.

## What we changed after the first round, and why

The first round produced 15 false alarms in four patterns. Each became a rule, and the two
patterns that weren't covered by tests became new eval cases (`clean_alternatives`, `clean_placeholder`):

| Pattern seen | Change |
|---|---|
| Ran every **alternative** install method (pipx, conda, pixi…) and flagged each missing tool (5) | Prompt: pick the one method a newcomer would use and run only that one |
| Flagged **ANSI colour codes** and date-dependent sample output as mismatches (5) | Prompt: compare meaning, not bytes; illustrative output is not a mismatch |
| Ran **placeholders** literally (`foobar.xlsx`, `path/to/…`) (4) | Prompt rule, plus a check in code: a command with an obvious placeholder is held back once and the agent is asked to substitute a real value |
| Ran commands the README never gave (1) | Prompt: only run README commands plus read-only inspection |

Two bugs in **our own sandbox** also turned up while checking bookmark.py, and both are fixed.
Aliases and shell functions from `source ~/.bashrc` were lost between commands. And clone steps
were skipped because the repo was already present; the agent now runs the README's
`git clone` + `cd` in `/tmp`.

We also changed one eval case. "Usage section above Setup section" was originally a broken case.
Real READMEs (xlsxgrep) showed that this layout is normal and newcomers handle it fine, so the
case is now a numbered Quick Start that genuinely runs the tool before installing it.

## Still wrong after the changes

- **Invented commands:** it still tries `--help` or a Python-API form the README never shows
  (duckargs, sparklines), despite the rule.
- **Unrecognized placeholders:** names without a marker (`foobar.xlsx`, `/folder`) slip past
  the code check (xlsxgrep).
- **Changed the README's command:** on bookmark.py it ran `git clone <url> /tmp/bookmark.py`,
  adding a folder name the README doesn't have, and so missed the clone/cd typo.
- **Lower recall:** it is now more conservative about output mismatches, and missed sparklines'
  changed example output.

The same pattern shows on the eval set. With the final prompt it caught **8/8 broken cases** in
two trials. Clean cases passed **3/4** in both trials: `clean_placeholder` was labelled
"works_with_gaps" because the agent counted creating a sample file as a workaround.
