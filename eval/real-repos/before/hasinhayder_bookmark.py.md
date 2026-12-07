# readme-stranger report: `https://github.com/hasinhayder/bookmark.py`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 9 commands)

The setup script completed and installed configuration into ~/.bashrc, but the Quick Start instructions are not literally usable as written in this checkout. The repo clone command creates a bookomark.py directory while the README tells you to cd into bookmark.py, and after setup the expected `bookmark` command was still not available in the current shell session.

## Findings

### 1. ❌ The repository is cloned from `https://github.com/hasinhayder/bookomark.py.git`, which creates a `bookomark.py` directory, but the README says to `cd bookmark.py`. That directory does not exist after the clone.
- **Category:** `wrong_command`  **README step:** Quick Start step 1: git clone / cd bookmark.py
- **Fix:** Change the `cd` instruction to `cd bookomark.py`, or rename the clone target so the directory name matches the later command.

```
Command: `git clone https://github.com/hasinhayder/bookomark.py.git` then `cd bookmark.py`
Error: `bash: line 4: cd: bookmark.py: Not a directory`
```

### 2. ❌ After running `./setup.sh`, the README says to restart the terminal and then use `bookmark`, but in this fresh shell session sourcing ~/.bashrc still left `bookmark` unavailable.
- **Category:** `wrong_order`  **README step:** Quick Start step 3: restart your terminal and start teleporting
- **Fix:** Update the Quick Start to explain how the command is made available in the current shell, or adjust setup so `bookmark` is actually on PATH immediately after setup. If restart is required, make that explicit and include a working in-session activation command.

```
Command: `source /root/.bashrc && bookmark --version`
Error: `bash: line 4: bookmark: command not found`
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python --version && sed -n '1,220p' readme.md` | 0 | 0.2 |
| 2 | readme | `git clone https://github.com/hasinhayder/bookomark.py.git` | 0 | 0.7 |
| 3 | readme | `cd bookmark.py` | 1 | 0.3 |
| 4 | inspect | `ls -la` | 0 | 0.3 |
| 5 | readme | `cd bookomark.py && ./setup.sh` | 0 | 0.5 |
| 6 | readme | `source /root/.bashrc && bookmark --version` | 127 | 0.3 |
| 7 | inspect | `grep -n "bookmark" -n /root/.bashrc \| sed -n '1,40p' && tail -n 40 /root/.bashrc` | 0 | 0.2 |
| 8 | inspect | `source /root/.bashrc && type bookmark && type goto` | 1 | 0.2 |
| 9 | inspect | `sed -n '1,220p' /work/bookomark.py/goto_function.sh \| nl -ba \| sed -n '1,220p'` | 0 | 0.2 |
