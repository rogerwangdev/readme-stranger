# readme-stranger report: `https://github.com/sashacmc/photo-importer`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.5, 39 commands)

The basic CLI workflow works after installing the PyPI package and substituting sample media directories. However, the README's Debian install command is not usable literally on a fresh noninteractive Debian image, and the Linux web UI instructions omit how to start/configure the server; the PyPI install also did not place the server config/assets where the defaults expect, so the web root returned 404 when started normally.

## Findings

### 1. ❌ The README never tells Linux users to start `photo-importer-server` before opening the web UI, so nothing is listening on port 8080 after installation.
- **Category:** `missing_step`  **README step:** Usage > Web Interface: Open http://<hostname>:8080 in a browser
- **Fix:** Add a Linux web-server start step, for example `photo-importer-server` (or systemd service instructions), before telling users to open `http://<hostname>:8080`.

```
Command: `curl -fsS http://localhost:8080/`
Error: `curl: (7) Failed to connect to localhost port 8080 after 0 ms: Couldn't connect to server`
```

### 2. ❌ After starting the installed server, the default `web_path` is `web`, but PyPI installs the web assets under `/usr/local/share/photo-importer/web`; `/etc/photo-importer.cfg` was not installed. As a result, the documented web URL returned 404.
- **Category:** `missing_step`  **README step:** Usage > Web Interface / Configuration
- **Fix:** Document creating/copying a config file that sets `web_path` to the installed asset directory, or fix the package/default config so `photo-importer-server` can find its web files after `pip install`. For pip installs this may be `/usr/local/share/photo-importer/web`.

```
Workaround command: `photo-importer-server > /tmp/photo-importer-server2.log 2>&1 &`
Check command: `curl -i http://localhost:8080/ | head -20`
Result: `HTTP/1.0 404 Not Found` with `Error code explanation: 404 - index.html.`
Inspection showed assets at `/usr/local/share/photo-importer/web/index.html` and no `/etc/photo-importer.cfg`.
```

### 3. ⚠️ A fresh Debian image needed `apt update` before the README's apt install command could locate packages.
- **Category:** `missing_step`  **README step:** Installing via PyPI: sudo apt install exiftran exiftool pmount pip
- **Fix:** Add `sudo apt update` before the apt install command.

```
Command: `sudo apt install exiftran exiftool pmount pip`
Error:
`E: Unable to locate package exiftran`
`E: Unable to locate package exiftool`
`E: Unable to locate package pmount`
`E: Unable to locate package pip`
```

### 4. ⚠️ The apt install command prompted for confirmation and aborted in this noninteractive environment because it lacks `-y`.
- **Category:** `wrong_command`  **README step:** Installing via PyPI: sudo apt install exiftran exiftool pmount pip
- **Fix:** Use `sudo apt install -y exiftran exiftool pmount pip` or tell users they must confirm the prompt interactively.

```
Command: `sudo apt install exiftran exiftool pmount pip`
Error:
`Do you want to continue? [Y/n] Abort.`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `sudo apt update`  (during: Installing via PyPI: install system dependencies; exit 0)
- `sudo apt install -y exiftran exiftool pmount pip`  (during: Installing via PyPI: install system dependencies non-interactively; exit 0)
- `photo-importer-server > /tmp/photo-importer-server.log 2>&1 &`  (during: Usage Web Interface: start the web server (not documented for Linux); exit 0)
- `pkill -f photo-importer-server || true; cd /tmp; photo-importer-server > /tmp/photo-importer-server2.log 2>&1 &`  (during: Usage Web Interface: start installed web server outside repo (not documented for Linux); exit 143)
- `photo-importer-server > /tmp/photo-importer-server2.log 2>&1 &`  (during: Usage Web Interface: start installed web server outside repo (not documented for Linux); exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && command -v pip \|\| true && command -v pipx \|\| true && command -v uv \|\| true && command -v conda \|` | 0 | 0.2 |
| 2 | readme | `sudo apt install exiftran exiftool pmount pip` | 100 | 0.3 |
| 3 | workaround | `sudo apt update` | 0 | 2.6 |
| 4 | readme | `sudo apt install exiftran exiftool pmount pip` | 1 | 1.4 |
| 5 | workaround | `sudo apt install -y exiftran exiftool pmount pip` | 0 | 6.9 |
| 6 | readme | `sudo pip install photo-importer` | 0 | 4.3 |
| 7 | inspect | `grep -R "extensions\\|jpg\\|jpeg" -n photo_importer photo-importer.cfg setup.py \| head -80` | 0 | 0.2 |
| 8 | readme | `mkdir -p /tmp/photo-importer-input && python - <<'PY' import base64, pathlib img = b'/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAP/` | 0 | 1.2 |
| 9 | readme | `photo-importer /tmp/photo-importer-input` | 0 | 0.8 |
| 10 | inspect | `find /tmp/photo-importer-input -maxdepth 2 -type f -printf '%P %s bytes\n' && cat log.txt \|\| true` | 0 | 0.3 |
| 11 | readme | `mkdir -p /tmp/photo-importer-input2 /tmp/photo-importer-output && python - <<'PY' import base64, pathlib img = b'/9j/4AA` | 0 | 0.7 |
| 12 | readme | `photo-importer /tmp/photo-importer-input2 /tmp/photo-importer-output` | 0 | 0.7 |
| 13 | inspect | `find /tmp/photo-importer-input2 /tmp/photo-importer-output -type f -printf '%p %s bytes\n' \| sort` | 0 | 0.3 |
| 14 | inspect | `curl -fsS http://localhost:8080/ \| head -20` | 0 | 0.2 |
| 15 | inspect | `curl -fsS http://localhost:8080/` | 7 | 0.2 |
| 16 | workaround | `photo-importer-server > /tmp/photo-importer-server.log 2>&1 &` | 0 | 0.2 |
| 17 | inspect | `sleep 2; cat /tmp/photo-importer-server.log; curl -fsS http://localhost:8080/ \| head -20` | 0 | 2.3 |
| 18 | inspect | `ls -l ~/.photo-importer.cfg /etc/photo-importer.cfg 2>&1 \|\| true` | 0 | 0.2 |
| 19 | inspect | `python - <<'PY' import photo_importer, pathlib, sys print(photo_importer.__file__) print(list(pathlib.Path(photo_importe` | 0 | 0.2 |
| 20 | inspect | `cd /tmp && python - <<'PY' import photo_importer, pathlib print(photo_importer.__file__) print(list(pathlib.Path(photo_i` | 0 | 0.3 |
| 21 | inspect | `type -a photo-importer; head -5 /work/photo-importer; head -5 /usr/local/bin/photo-importer 2>/dev/null \|\| true; echo ` | 0 | 0.2 |
| 22 | inspect | `cd /tmp` | 0 | 0.2 |
| 23 | readme | `mkdir -p /tmp/photo-importer-input3 && python - <<'PY' import base64, pathlib img = b'/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAP` | 0 | 0.4 |
| 24 | readme | `photo-importer /tmp/photo-importer-input3` | 0 | 0.5 |
| 25 | readme | `mkdir -p /tmp/photo-importer-input4 /tmp/photo-importer-output4 && python - <<'PY' import base64, pathlib img = b'/9j/4A` | 0 | 0.7 |
| 26 | readme | `photo-importer /tmp/photo-importer-input4 /tmp/photo-importer-output4` | 0 | 0.7 |
| 27 | inspect | `find /tmp/photo-importer-output4 -type f -printf '%P %s bytes\n'` | 0 | 0.2 |
| 28 | workaround | `pkill -f photo-importer-server \|\| true; cd /tmp; photo-importer-server > /tmp/photo-importer-server2.log 2>&1 &` | 143 | 0.2 |
| 29 | inspect | `pwd; pgrep -af photo-importer \|\| true; cat /tmp/photo-importer-server2.log 2>/dev/null \|\| true` | 0 | 0.2 |
| 30 | workaround | `photo-importer-server > /tmp/photo-importer-server2.log 2>&1 &` | 0 | 0.2 |
| 31 | inspect | `sleep 2; cat /tmp/photo-importer-server2.log; curl -fsS http://localhost:8080/ \| grep -m1 'Photo Importer Server'` | 1 | 2.2 |
| 32 | inspect | `pgrep -af photo-importer-server \|\| true; python - <<'PY' import photo_importer, pathlib, os base=pathlib.Path(photo_im` | 0 | 0.2 |
| 33 | inspect | `sed -n '1,220p' /work/photo_importer/server.py; sed -n '1,220p' /work/setup.py` | 0 | 0.2 |
| 34 | inspect | `grep -R "share/photo\\|index.html\\|chdir\\|web" -n /usr/local/lib/python3.12/site-packages/photo_importer/server.py /us` | 0 | 0.2 |
| 35 | inspect | `python - <<'PY' from photo_importer.config import Config cfg=Config().read('/etc/photo-importer.cfg') print(cfg['server'` | 0 | 0.2 |
| 36 | inspect | `sed -n '1,120p' /usr/local/lib/python3.12/site-packages/photo_importer/config.py; sed -n '1,120p' /usr/local/bin/photo-i` | 0 | 0.2 |
| 37 | inspect | `find /usr/local -path '*photo-importer.cfg' -o -path '*photo-importer.service' -o -path '*photo-importer/web/index.html'` | 0 | 0.2 |
| 38 | inspect | `cat /usr/local/lib/python3.12/site-packages/etc/photo-importer.cfg \| sed -n '1,120p'` | 0 | 0.2 |
| 39 | inspect | `grep -n "argparse\\|Config" -A80 /usr/local/lib/python3.12/site-packages/photo_importer/server.py \| tail -80` | 0 | 0.2 |
