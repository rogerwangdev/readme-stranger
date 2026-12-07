# readme-stranger report: `https://github.com/zazuum/xlsxgrep`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 10 commands)

The README’s basic usage works after installing the package and creating a sample spreadsheet. However, the documented `python -m xlsxgrep --version` path fails because the package has no `__main__`, and the README omits that dependency installation is required before the CLI runs from the checkout.

## Findings

### 1. ❌ Running the module as shown via `python -m xlsxgrep --version` fails on a fresh checkout because required dependencies are not installed in the environment.
- **Category:** `missing_dependency`  **README step:** Usage/Version from README command line options
- **Fix:** Add an installation step before the usage examples, or instruct users to run `pip install xlsxgrep` first.

```
`python -m xlsxgrep --version` -> `ModuleNotFoundError: No module named 'pyexcel'`
```

### 2. ❌ `python -m xlsxgrep --version` does not work because the package cannot be executed as a module.
- **Category:** `wrong_command`  **README step:** Usage/Version from README command line options
- **Fix:** Either add a `xlsxgrep/__main__.py` entry point or change the README to use the installed console script `xlsxgrep --version`.

```
`python -m xlsxgrep --version` -> `No module named xlsxgrep.__main__; 'xlsxgrep' is a package and cannot be directly executed`
```

### 3. ⚠️ The example assumes an existing spreadsheet file, but the README never provides one, so a newcomer cannot run the example literally from the README alone.
- **Category:** `missing_step`  **README step:** Examples section: xlsxgrep -i "foo" foobar.xlsx
- **Fix:** Add a minimal sample file creation step or state that the user should replace `foobar.xlsx` with any existing spreadsheet.

```
Attempting the example required creating `/work/foobar.xlsx` manually before the command could succeed.
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `pip install xlsxgrep`  (during: Installation section (pip install xlsxgrep); exit 0)
- `python - <<'PY'
from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws['A1'] = 'foo'
ws['A2'] = 'bar'
wb.save('/work/foobar.xlsx')
PY`  (during: Examples section needs a sample file to search; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python --version && pip --version` | 0 | 1.2 |
| 2 | inspect | `sed -n '1,220p' README.md` | 0 | 0.2 |
| 3 | readme | `python -m xlsxgrep --version` | 1 | 0.3 |
| 4 | inspect | `cat setup.cfg && printf '\n---\n' && sed -n '1,120p' xlsxgrep/__init__.py` | 0 | 0.2 |
| 5 | workaround | `pip install xlsxgrep` | 0 | 3.7 |
| 6 | readme | `python -m xlsxgrep --version` | 1 | 0.4 |
| 7 | readme | `xlsxgrep --version` | 0 | 0.4 |
| 8 | readme | `xlsxgrep -h \| head -n 20` | 0 | 0.4 |
| 9 | workaround | `python - <<'PY' from openpyxl import Workbook wb = Workbook() ws = wb.active ws['A1'] = 'foo' ws['A2'] = 'bar' wb.save('` | 0 | 0.4 |
| 10 | readme | `xlsxgrep -i "foo" foobar.xlsx` | 0 | 0.4 |
