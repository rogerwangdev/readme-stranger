# readme-stranger report: `https://github.com/bloombar/gitlogstats`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 6 commands)

The install and single-repository usage example worked after installing the package with pip, and the help output matched the README. The batch `-rf repos.txt` example failed on the provided `repos.txt` because one listed repository could not be cloned, so the README’s example is not reliably runnable as written in this environment.

## Findings

### 1. ❌ Running the README’s batch example with the provided `repos.txt` fails during cloning a repository in the list.
- **Category:** `wrong_command`  **README step:** Output the contributions of all developers to a set of repositories stored in a file named `repos.txt`
- **Fix:** Either replace `repos.txt` with a file whose repositories can be cloned reliably, or note that the example depends on network access and available public repositories and may fail otherwise.

```
`gitlogstats -rf repos.txt` -> `CalledProcessError: Command '['git', 'clone', 'https://github.com/nyu-software-engineering/course-materials', '/work/repos/course-materials']' returned non-zero exit status 128.`
```

### 2. ⚠️ The README says `gitlogstats` can be installed with `pip`, but the checked-out repo was not importable/runnable until I installed the published package from PyPI instead of the local source tree.
- **Category:** `other`  **README step:** Install
- **Fix:** Add local installation instructions, e.g. `pip install -e .` or `pip install -e ".[dev]"`, so a newcomer using the cloned repository can run the tool without relying on the PyPI release.

```
`python -m gitlogstats --help` -> `/usr/local/bin/python: No module named gitlogstats`; then `pip install gitlogstats` succeeded and `gitlogstats --help` worked.
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `pip install gitlogstats`  (during: Install gitlogstats with pip; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python --version && python -m gitlogstats --help` | 1 | 0.3 |
| 2 | workaround | `pip install gitlogstats` | 0 | 1.9 |
| 3 | readme | `gitlogstats --help \| sed -n '1,40p'` | 0 | 0.3 |
| 4 | readme | `gitlogstats -r https://github.com/bloombar/gitlogstats.git \| sed -n '1,20p'` | 0 | 0.8 |
| 5 | readme | `gitlogstats -rf repos.txt \| sed -n '1,20p'` | 0 | 1.5 |
| 6 | inspect | `sed -n '1,20p' repos.txt` | 0 | 0.2 |
