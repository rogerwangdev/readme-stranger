# readme-stranger on 8 real repos (v0.1.0, gpt-5.4-mini, 2026-12-07)

These are 8 small, active Python CLI projects on GitHub (21–243 stars). We picked ones that need no API
keys, accounts, GPU or GUI. Each finding was checked by hand against the repo's real README,
code and PyPI release.

- **Real:** the README really is wrong or incomplete.
- **Env:** the result comes from the test container (no TTY, minimal image), not from the README.
- **False:** the agent was wrong.

| Repo | Verdict | Findings | Real | Env | False |
|---|---|---|---|---|---|
| [eriknyquist/duckargs](eriknyquist_duckargs.md) | works | 0 | 0 | 0 | 0 |
| [hasinhayder/bookmark.py](hasinhayder_bookmark.py.md) | works_with_gaps | 2 | 1 | 1 | 0 |
| [AlTosterino/ADR-py](AlTosterino_ADR-py.md) | works_with_gaps | 2 | 1 | 0 | 1 |
| [bloombar/gitlogstats](bloombar_gitlogstats.md) | works_with_gaps | 2 | 1 | 0 | 1 |
| [dribnif/tt](dribnif_tt.md) | works_with_gaps | 3 | 1 | 2 | 0 |
| [deeplook/sparklines](deeplook_sparklines.md) | works_with_gaps | 6 | 1 | 0 | 5 |
| [zazuum/xlsxgrep](zazuum_xlsxgrep.md) | works_with_gaps | 3 | 0 | 0 | 3 |
| [hugovk/norwegianblue](hugovk_norwegianblue.md) | works_with_gaps | 5 | 0 | 0 | 5 |
| **Total** | | **23** | **5** | **3** | **15** |

## The 5 real README problems

1. **bookmark.py:** the clone URL is `.../bookomark.py.git`, which creates a `bookomark.py/`
   folder, but the next line says `cd bookmark.py`. A newcomer's second command fails.
2. **ADR-py:** the README documents `adr list`, but `pip install adr` (0.5.0, the install
   step in the README) has no `list` command. The README describes unreleased code.
3. **gitlogstats:** the example `repos.txt` used by the batch examples lists
   `nyu-software-engineering/course-materials`, which no longer exists, so `gitlogstats -rf repos.txt` fails.
4. **sparklines:** the first Python example shows `▁▃▅▆█ ▅▃▁`. The current release prints `▁▃▄▆█ ▄▃▁`.
5. **tt (minor):** the example `SHEET_FILE=/home/johnson/timesheets/...` fails unless the folder
   already exists, and the README doesn't say to create it.

## What the agent got wrong, and what this changed

The tool finds real problems, but **15 of 23 findings were false**. Almost all fall into four patterns:

| Pattern | Count | Example |
|---|---|---|
| Treated **alternative** install methods as steps to run in sequence | 5 | norwegianblue offers pipx / conda / pixi / source; the agent tried all of them and flagged each missing tool |
| Flagged **terminal rendering** (ANSI colour codes) as output mismatch | 5 | sparklines' inverted bars are drawn with reverse video, which looks right in a real terminal |
| Treated **placeholders** as literal (`foobar.xlsx`, "create this file") or ran steps before the README's own instructions | 4 | xlsxgrep, ADR-py, gitlogstats |
| Ran a command the README never gave, then blamed the README | 1 | xlsxgrep `python -m xlsxgrep` |

The eval set in [`../cases.json`](../cases.json) never had alternatives, placeholders or colour
output, so it scored 10/10 while real READMEs exposed these gaps.
