# readme-stranger report: `https://github.com/sashacmc/photo-importer`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 8 commands)

The README’s installation command worked once the package was installed with pip, and the CLI is present. However, the usage example could not be completed in this fresh environment because the tool stalls immediately while scanning the sample input, so the quickstart does not fully validate as written.

## Findings

### 1. ⚠️ The README instructs readers to install system packages with apt before using the source install, but in this environment those commands were not available to test and the README does not note that the CLI also needs `exiftool`/`jpegtran`/`pmount` to be installed separately for runtime use.
- **Category:** `other`  **README step:** Installing from Source
- **Fix:** State explicitly that the CLI/web features require external binaries at runtime and list how to verify/install them on Debian-based systems, or make the source-install section self-contained with all prerequisites.

```
Command: `command -v exiftool || true && command -v exiftran || true && command -v jpegtran || true && command -v pmount || true && command -v photo-importer && photo-importer --help` showed only `/usr/local/bin/photo-importer`; the system tools were absent from PATH.
```

### 2. ⚠️ The in-place usage example did not complete in this environment; running the documented command against a sample directory never returned and timed out even in dry-run mode, so the quickstart is not reproducible as written here.
- **Category:** `other`  **README step:** Usage / Command-Line Interface
- **Fix:** Add a minimal example input that is known to finish quickly, or document expected behavior when the input directory contains no valid media files so newcomers can confirm the command is working.

```
Command: `photo-importer /tmp/photo-importer-sample/in` and later `photo-importer -d /tmp/photo-importer-sample/in` both exited with `124` after printing only `Scan...` and timing out.
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `cd /work && photo-importer /tmp/photo-importer-sample/in`  (during: Re-run the in-place CLI usage example after the first attempt timed out; exit 124)
- `cd /work && python - <<'PY'
from pathlib import Path
p=Path('/tmp/photo-importer-sample/in/test.jpg')
p.write_bytes(b'not a real jpeg')
print(p)
PY
photo-importer -d /tmp/photo-importer-sample/in`  (during: Try the in-place CLI example in dry-run mode to complete the usage check; exit 124)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `cd /work && python --version && ls -la && sed -n '1,220p' README.md` | 0 | 0.2 |
| 2 | inspect | `cd /work && sed -n '1,200p' setup.py && printf '\n---\n' && sed -n '1,200p' requirements.txt && printf '\n---\n' && find` | 0 | 0.3 |
| 3 | readme | `cd /work && python -m pip install -e .` | 0 | 7.8 |
| 4 | inspect | `cd /work && command -v exiftool \|\| true && command -v exiftran \|\| true && command -v jpegtran \|\| true && command -` | 0 | 0.3 |
| 5 | readme | `cd /work && mkdir -p /tmp/photo-importer-sample/in && : > /tmp/photo-importer-sample/in/test.jpg && photo-importer /tmp/` | 124 | 10.0 |
| 6 | workaround | `cd /work && photo-importer /tmp/photo-importer-sample/in` | 124 | 60.0 |
| 7 | workaround | `cd /work && python - <<'PY' from pathlib import Path p=Path('/tmp/photo-importer-sample/in/test.jpg') p.write_bytes(b'no` | 124 | 60.0 |
| 8 | inspect | `cd /work && photo-importer -h` | 0 | 0.3 |
