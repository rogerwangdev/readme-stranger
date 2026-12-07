# readme-stranger report: `https://github.com/zazuum/xlsxgrep`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.4-mini, 6 commands)

The installation and both example searches worked, but the README's examples assume a workbook and folder that are not provided in the repository. I had to create a sample XLSX file and a sample directory to run the documented commands successfully.

## Findings

### 1. ⚠️ The example command refers to `foobar.xlsx`, but the README does not provide that file or a step to create it, so a newcomer cannot run the example as written.
- **Category:** `missing_step`  **README step:** Examples: `xlsxgrep -i "foo" foobar.xlsx`
- **Fix:** Add a short setup step before the examples that creates or points to a sample spreadsheet, or replace the example with a file shipped in the repository.

```
Command: `xlsxgrep -i "foo" foobar.xlsx`
Error: `foobar.xlsx File or folder not found.`
```

### 2. ⚠️ The example command refers to `/folder`, but the README does not provide that directory or explain what files it should contain.
- **Category:** `missing_step`  **README step:** Examples: `xlsxgrep -c -H "(?i)foo|bar" /folder`
- **Fix:** Either include a sample directory in the repository or change the example to use an existing path that a new user can run immediately.

```
Command: `xlsxgrep -c -H "(?i)foo|bar" /folder`
The command only worked after creating a local test directory and copying a sample workbook into it.
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `python - <<'PY'
from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws['A1'] = 'foo'
ws['A2'] = 'bar'
wb.save('/work/foobar.xlsx')
PY`  (during: Create a sample spreadsheet for the example command; exit 0)
- `mkdir -p /work/folder && cp /work/foobar.xlsx /work/folder/ && xlsxgrep -c -H "(?i)foo|bar" /work/folder`  (during: Examples: `xlsxgrep -c -H "(?i)foo|bar" /folder`; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && python --version && pip --version` | 0 | 1.0 |
| 2 | readme | `pip install xlsxgrep` | 0 | 3.4 |
| 3 | readme | `xlsxgrep -i "foo" foobar.xlsx` | 1 | 0.5 |
| 4 | workaround | `python - <<'PY' from openpyxl import Workbook wb = Workbook() ws = wb.active ws['A1'] = 'foo' ws['A2'] = 'bar' wb.save('` | 0 | 0.4 |
| 5 | readme | `xlsxgrep -i "foo" foobar.xlsx` | 0 | 0.4 |
| 6 | workaround | `mkdir -p /work/folder && cp /work/foobar.xlsx /work/folder/ && xlsxgrep -c -H "(?i)foo\|bar" /work/folder` | 0 | 0.4 |
