# readme-stranger report: `https://github.com/abhixdd/UptimeKit-CLI`

**Verdict: ❌ broken**  (model: gpt-5.5, 39 commands)

Installation and basic daemon/add commands worked, but README usage does not get a newcomer to a working status/dashboard in this environment. Several README examples also conflict when run in order because they reuse monitor names, and all documented non-interactive edit examples failed with a validation error.

## Findings

### 1. ❌ The documented `status` dashboard commands fail in a non-interactive/no-TTY terminal and also display 'No monitors found' even after monitors were added successfully. The README does not mention that these commands require an interactive TTY or provide a non-TUI fallback for checking monitors.
- **Category:** `other`  **README step:** Quick Start: View dashboard / View detailed stats / View only monitors in a specific group
- **Fix:** Document that `status`/`st` and detail views require an interactive TTY, and add a non-interactive/list command or flag for scripted/headless use. Also ensure the dashboard reads and displays monitors that were just added, or document any required wait/restart step if one is actually needed.

```
Command: `upkit status`
Output included: `No monitors found. Run \`uptimekit add\` to add one.` after `upkit add` succeeded, then `ERROR Raw mode is not supported on the current process.stdin, which Ink uses as input stream by default.`
The same raw-mode error occurred for `upkit status 1`, `upkit status -g dev`, `upkit st`, and `upkit st -g production`.
```

### 2. ❌ Documented `upkit edit` commands using flags failed with a validation error, so the README's non-interactive edit examples do not work as written.
- **Category:** `other`  **README step:** Monitor Grouping: Editing Monitor Groups / Webhooks Usage: edit existing monitor / Examples: Move monitor to different group
- **Fix:** Fix the edit command so omitted `retries` does not validate as zero/invalid, or document the required retries flag/value if one is necessary (and include it in all edit examples).

```
Command: `upkit edit 1 -g production`
Output: `Validation Error:\n- retries: Number must be greater than 0`
The same error occurred for `upkit edit 1 -g none`, `upkit edit 1 -w https://example.com/webhook`, `upkit edit 1 -w none`, and `upkit edit 1 -g staging`.
```

### 3. ⚠️ The README examples, when followed in order, reuse/generated duplicate monitor names, causing later examples to fail even though the user is following the README literally.
- **Category:** `other`  **README step:** Monitor Types: DNS
- **Fix:** Use unique names in each example (for example `-n "Google DNS"`) or tell readers to run `upkit clear`/`upkit reset` before starting a separate example section.

```
Command: `upkit add google.com -t dns -i 60`
Output: `Error adding monitor: Monitor with name 'google' already exists.` This happened after the Quick Start had already added `upkit add https://google.com -t http -i 30 -n "Google"`.
```

### 4. ⚠️ Repeated group examples reuse names already created in Quick Start, so following the README sequentially produces duplicate-name failures.
- **Category:** `other`  **README step:** Monitor Grouping: Adding Monitors to Groups / Examples: Add monitors to groups
- **Fix:** Make repeated examples self-contained by using distinct names, or explicitly say each section is independent and should be run after `upkit reset`/`upkit clear`.

```
Command: `upkit add https://api.dev.com -t http -i 30 -n "Dev API" -g dev`
Output: `Error adding monitor: Monitor with name 'Dev API' already exists.`
Later examples also failed with `Monitor with name 'Dev API' already exists.` and `Monitor with name 'Prod API' already exists.`
```

### 5. ⚠️ The webhook example reuses `My Website` immediately after the previous example creates the same monitor name, so it fails when examples are run in order.
- **Category:** `other`  **README step:** Examples: Monitor with webhook notifications
- **Fix:** Use a different example name such as `"My Website Webhook"`, or instruct users to edit the existing monitor instead of adding a second one with the same name.

```
Command: `upkit add https://mysite.com -t http -i 30 -n "My Website" -w https://example.com/webhook`
Output: `Error adding monitor: Monitor with name 'My Website' already exists.`
```

### 6. ⚠️ The documented delete-group command prompts for confirmation, which is not mentioned in the README and cannot complete in non-interactive use as written.
- **Category:** `other`  **README step:** Monitor Grouping: Managing Groups - Delete a group
- **Fix:** Mention that group deletion is interactive, show the required confirmation, and document a non-interactive `--yes`/`--force` option if available.

```
Command: `upkit group delete staging`
Output: `This will ungroup 1 monitor from 'staging'. ... Continue? (y/N):`
```

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | readme | `cd /work && npm install -g uptimekit` | 0 | 8.9 |
| 2 | readme | `upkit start` | 0 | 1.3 |
| 3 | readme | `upkit add https://google.com -t http -i 30 -n "Google"` | 0 | 1.3 |
| 4 | readme | `upkit add https://api.dev.com -t http -i 30 -n "Dev API" -g dev` | 0 | 1.3 |
| 5 | readme | `upkit status` | 0 | 1.4 |
| 6 | readme | `upkit status 1` | 0 | 1.4 |
| 7 | readme | `upkit status -g dev` | 0 | 1.7 |
| 8 | inspect | `ls -la ~/.uptimekit /root/.uptimekit 2>/dev/null \|\| true && find /root -maxdepth 3 -iname '*uptime*' -o -iname '*upkit` | 0 | 0.2 |
| 9 | inspect | `cat /root/.uptimekit/daemon.log && node -e "const Database=require('better-sqlite3'); const db=new Database('/root/.upti` | 1 | 0.3 |
| 10 | inspect | `command -v sqlite3 \|\| true` | 0 | 0.2 |
| 11 | inspect | `node -e "const Database=require('/usr/local/lib/node_modules/uptimekit/node_modules/better-sqlite3'); const db=new Datab` | 0 | 0.3 |
| 12 | readme | `upkit add https://example.com -t http -i 30` | 0 | 1.3 |
| 13 | readme | `upkit add 8.8.8.8 -t icmp -i 10` | 0 | 1.3 |
| 14 | readme | `upkit add google.com -t dns -i 60` | 0 | 1.3 |
| 15 | readme | `upkit add example.com -t ssl -i 3600 -n "Example SSL"` | 0 | 1.4 |
| 16 | readme | `upkit add https://api.dev.com -t http -i 30 -n "Dev API" -g dev` | 0 | 1.3 |
| 17 | readme | `upkit add https://api.staging.com -t http -i 30 -n "Staging API" -g staging` | 0 | 1.6 |
| 18 | readme | `upkit add https://api.prod.com -t http -i 30 -n "Prod API" -g production` | 0 | 1.3 |
| 19 | readme | `upkit status -g dev` | 0 | 1.8 |
| 20 | readme | `upkit status -g production` | 0 | 1.5 |
| 21 | readme | `upkit group` | 0 | 1.3 |
| 22 | readme | `upkit group rename dev development` | 0 | 1.4 |
| 23 | readme | `upkit group delete staging` | 0 | 1.3 |
| 24 | readme | `upkit edit 1 -g production` | 0 | 1.3 |
| 25 | readme | `upkit edit 1 -g none` | 0 | 1.4 |
| 26 | readme | `upkit add https://mysite.com -t http -n "My Site" -w https://example.com/webhook` | 0 | 1.3 |
| 27 | readme | `upkit edit 1 -w https://example.com/webhook` | 0 | 1.3 |
| 28 | readme | `upkit edit 1 -w none` | 0 | 1.3 |
| 29 | readme | `upkit add https://mysite.com -t http -i 30 -n "My Website"` | 0 | 1.4 |
| 30 | readme | `upkit add https://mysite.com -t http -i 30 -n "My Website" -w https://example.com/webhook` | 0 | 1.3 |
| 31 | readme | `upkit add 8.8.8.8 -t icmp -i 10 -n "Google DNS"` | 0 | 1.4 |
| 32 | readme | `upkit add github.com -t dns -i 60 -n "GitHub DNS"` | 0 | 1.3 |
| 33 | readme | `upkit add mysite.com -t ssl -i 3600 -n "My Site SSL"` | 0 | 1.3 |
| 34 | readme | `upkit add https://api.dev.com -t http -i 30 -n "Dev API" -g dev` | 0 | 1.3 |
| 35 | readme | `upkit add https://api.prod.com -t http -i 30 -n "Prod API" -g production` | 0 | 1.3 |
| 36 | readme | `upkit st` | 0 | 1.5 |
| 37 | readme | `upkit st -g production` | 0 | 1.5 |
| 38 | readme | `upkit group` | 0 | 1.3 |
| 39 | readme | `upkit edit 1 -g staging` | 0 | 1.3 |
