# readme-stranger report: `https://github.com/reubano/csv2ofx`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.5, 39 commands)

The basic install and default CLI examples work, and the OFX library example works after substituting a sample CSV. Several README examples are stale or incomplete: the QIF library example imports a nonexistent package, relative date parsing shown in the CLI fails, the yoodlee mapping name is misspelled, and the UBS csvtrim special case needs both PATH guidance and a system locale that the README does not mention.

## Findings

### 1. ❌ The QIF library example imports `tabutils.io`, but `tabutils` is not installed by `pip install csv2ofx` and is not available on PyPI. Using the same `meza.io` import style as the OFX example worked.
- **Category:** `wrong_command`  **README step:** Library Examples: normal QIF usage
- **Fix:** Change the QIF example imports to `from meza.io import read_csv, IterStringIO`, or document the correct install source for `tabutils` if it is still required.

```
Command: python QIF README snippet with only `path/to/file.csv` replaced by `/tmp/csv2ofx-readme/file.csv`
Error: `ModuleNotFoundError: No module named 'tabutils'`
Workaround command: `pip install tabutils`
Error: `ERROR: No matching distribution found for tabutils`
```

### 2. ❌ The README's relative date example using `-s '-1 year' -e yesterday` fails; the parser does not accept `-1 year`. Concrete dates worked.
- **Category:** `wrong_command`  **README step:** CLI Examples: specify date range from one year ago to yesterday with qif output
- **Fix:** Replace the example with supported date formats, e.g. `csv2ofx -s 2024-01-01 -e 2024-12-31 -q file.csv`, or implement/document the dependency needed for natural-language relative dates.

```
Command: `csv2ofx -s '-1 year' -e yesterday -q file.csv`
Error: `dateutil.parser._parser.ParserError: Unknown string format: -1 year`
Workaround command: `csv2ofx -s '2015-01-01' -e '2015-12-31' -q file.csv` succeeded.
```

### 3. ❌ The README says to use mapping `yoodlee`, but the installed CLI only offers `yodlee`.
- **Category:** `wrong_command`  **README step:** CLI Examples: use yoodlee settings
- **Fix:** Change `csv2ofx -m yoodlee file.csv` to `csv2ofx -m yodlee file.csv`, and consider adding a note that this mapping expects Yodlee-specific CSV columns.

```
Command: `csv2ofx -m yoodlee file.csv`
Error: `csv2ofx: error: argument -m/--mapping: invalid choice: 'yoodlee' ... yodlee`
```

### 4. ⚠️ The README says `csvtrim` is shipped, but after `pip install csv2ofx` the command is not on PATH. I had to locate it in the source checkout and add `/work/csv2ofx/utilz` to PATH.
- **Category:** `missing_step`  **README step:** Special cases: csvtrim untrimmed.csv | csv2ofx -m ubs-ch-fr
- **Fix:** Document how to run the script, e.g. `python -m csv2ofx...` if available, `csv2ofx/utilz/csvtrim ...` from a source checkout, or package/install `csvtrim` as a console script.

```
Command: `csvtrim untrimmed.csv | csv2ofx -m ubs-ch-fr`
Error: `bash: line 5: csvtrim: command not found`
Workaround command: `export PATH="/work/csv2ofx/utilz:$PATH"`
```

### 5. ⚠️ The UBS mapping requires the `fr_CH` locale, which was not present on the fresh Linux machine. Importing the mapping failed until I installed/generated that locale.
- **Category:** `missing_system_tool`  **README step:** Special cases: csvtrim untrimmed.csv | csv2ofx -m ubs-ch-fr
- **Fix:** Add a prerequisite for the UBS Switzerland mapping: the system must provide `fr_CH` (or `fr_CH.UTF-8`) locale, with example Debian commands to install/generate it.

```
Command: `csvtrim untrimmed.csv | csv2ofx -m ubs-ch-fr`
Error: `locale.Error: unsupported locale setting` from `locale.setlocale(locale.LC_NUMERIC, 'fr_CH')`
Workaround command: `apt-get update && apt-get install -y locales && echo 'fr_CH ISO-8859-1' >> /etc/locale.gen && echo 'fr_CH.UTF-8 UTF-8' >> /etc/locale.gen && locale-gen`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `pip install tabutils`  (during: Library Examples: normal QIF usage; exit 1)
- `python - <<'PY'
import itertools as it

from meza.io import read_csv, IterStringIO
from csv2ofx import utils
from csv2ofx.qif import QIF
from csv2ofx.mappings.default import mapping

qif = QIF(mapping)
records = read_csv('/tmp/csv2ofx-readme/file.csv', has_header=True)
groups = qif.gen_groups(records)
trxns = qif.gen_trxns(groups)
cleaned_trxns = qif.clean_trxns(trxns)
data = utils.gen_data(cleaned_trxns)
content = it.chain([qif.gen_body(data), qif.footer()])

for line in IterStringIO(content):
    print(line)
PY`  (during: Library Examples: normal QIF usage (using meza.io instead of tabutils.io); exit 0)
- `csv2ofx -s '2015-01-01' -e '2015-12-31' -q file.csv`  (during: CLI Examples: date range with qif output (using concrete dates instead of README relative dates); exit 0)
- `csv2ofx -m yodlee file.csv`  (during: CLI Examples: use yoodlee settings (corrected mapping spelling to yodlee); exit 1)
- `csv2ofx -m yodlee yodlee.csv`  (during: CLI Examples: use yoodlee settings (corrected mapping spelling, with Yodlee-shaped sample CSV); exit 1)
- `apt-get update && apt-get install -y locales && echo 'fr_CH ISO-8859-1' >> /etc/locale.gen && echo 'fr_CH.UTF-8 UTF-8' >> /etc/locale.gen && locale-gen`  (during: Special cases: provide fr_CH locale required by ubs-ch-fr mapping; exit 0)
- `csv2ofx -m ubs-ch-fr /work/data/test/ubs-ch-fr_trimmed.csv | head -20`  (during: Special cases: verify ubs-ch-fr works after adding fr_CH locale using trimmed sample; exit 0)
- `export PATH="/work/csv2ofx/utilz:$PATH"`  (during: Special cases: make shipped utilz/csvtrim available as csvtrim; exit 0)
- `csvtrim untrimmed.csv | csv2ofx -m ubs-ch-fr | head -20`  (during: Special cases: rerun csvtrim untrimmed.csv | csv2ofx -m ubs-ch-fr after PATH and locale workarounds; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | readme | `pip install csv2ofx` | 0 | 7.1 |
| 2 | readme | `mkdir -p /tmp/csv2ofx-readme && cat > /tmp/csv2ofx-readme/file.csv <<'EOF' Account,Date,Amount,Reference,Description,Not` | 0 | 0.2 |
| 3 | readme | `python - <<'PY' import itertools as it  from meza.io import read_csv, IterStringIO from csv2ofx import utils from csv2of` | 0 | 0.4 |
| 4 | readme | `python - <<'PY' import itertools as it  from tabutils.io import read_csv, IterStringIO from csv2ofx import utils from cs` | 1 | 0.2 |
| 5 | workaround | `pip install tabutils` | 1 | 0.9 |
| 6 | workaround | `python - <<'PY' import itertools as it  from meza.io import read_csv, IterStringIO from csv2ofx import utils from csv2of` | 0 | 0.4 |
| 7 | readme | `csv2ofx -h` | 0 | 0.4 |
| 8 | readme | `cd /tmp/csv2ofx-readme` | 0 | 0.2 |
| 9 | readme | `csv2ofx file.csv file.ofx` | 0 | 0.4 |
| 10 | inspect | `ls -l file.ofx && head -5 file.ofx` | 0 | 0.2 |
| 11 | readme | `mkdir -p ~/Downloads && cp file.csv ~/Downloads/transactions.csv` | 0 | 0.2 |
| 12 | readme | `csv2ofx ~/Downloads/transactions.csv` | 0 | 0.4 |
| 13 | readme | `cat file.csv \| csv2ofx` | 0 | 0.4 |
| 14 | readme | `csv2ofx -q file.csv` | 0 | 0.4 |
| 15 | readme | `csv2ofx -s '-1 year' -e yesterday -q file.csv` | 1 | 0.4 |
| 16 | workaround | `csv2ofx -s '2015-01-01' -e '2015-12-31' -q file.csv` | 0 | 0.4 |
| 17 | inspect | `find /work -maxdepth 3 -type f \| sed 's#/work/##' \| head -80` | 0 | 0.2 |
| 18 | readme | `csv2ofx -m yoodlee file.csv` | 2 | 0.4 |
| 19 | inspect | `find /work/data/test -iname '*yod*' -o -iname '*yoo*'` | 0 | 0.2 |
| 20 | workaround | `csv2ofx -m yodlee file.csv` | 1 | 0.4 |
| 21 | inspect | `python - <<'PY' import inspect from csv2ofx.mappings import yodlee print(yodlee.mapping) PY` | 0 | 0.4 |
| 22 | readme | `cat > /tmp/csv2ofx-readme/yodlee.csv <<'EOF' Account Name,Date,Transaction Type,Amount,Currency,Original Description,Use` | 0 | 0.2 |
| 23 | workaround | `csv2ofx -m yodlee yodlee.csv` | 1 | 0.4 |
| 24 | inspect | `ls -l /work/utilz \|\| true && head -40 /work/utilz/csvtrim 2>/dev/null \|\| true` | 0 | 0.2 |
| 25 | inspect | `find /work -maxdepth 3 -iname '*csvtrim*' -o -type d -name 'utilz'` | 0 | 0.2 |
| 26 | inspect | `command -v csvtrim \|\| true` | 0 | 0.2 |
| 27 | readme | `cp /work/data/test/ubs-ch-fr_trimmed.csv /tmp/csv2ofx-readme/untrimmed.csv` | 0 | 0.2 |
| 28 | readme | `csvtrim untrimmed.csv \| csv2ofx -m ubs-ch-fr` | 1 | 0.5 |
| 29 | inspect | `head -80 /work/csv2ofx/utilz/csvtrim && ls /work/data/test/ubs*` | 0 | 0.2 |
| 30 | inspect | `locale -a \| grep -E 'fr_CH\|en_US' \|\| true` | 0 | 0.2 |
| 31 | inspect | `head -5 /work/data/test/ubs-ch-fr_trimmed.csv && python - <<'PY' import importlib.util p='/work/csv2ofx/mappings/ubs-ch-` | 0 | 0.3 |
| 32 | workaround | `apt-get update && apt-get install -y locales && echo 'fr_CH ISO-8859-1' >> /etc/locale.gen && echo 'fr_CH.UTF-8 UTF-8' >` | 0 | 11.2 |
| 33 | workaround | `csv2ofx -m ubs-ch-fr /work/data/test/ubs-ch-fr_trimmed.csv \| head -20` | 0 | 0.4 |
| 34 | readme | `cat > /tmp/csv2ofx-readme/untrimmed.csv <<'EOF' ;;;Produit;;Monn.;;;Description;;;Date de valeur;Description 1;Descripti` | 0 | 0.2 |
| 35 | workaround | `export PATH="/work/csv2ofx/utilz:$PATH"` | 0 | 0.2 |
| 36 | workaround | `csvtrim untrimmed.csv \| csv2ofx -m ubs-ch-fr \| head -20` | 0 | 0.4 |
| 37 | readme | `cd /work` | 0 | 0.2 |
| 38 | inspect | `command -v tox \|\| true` | 0 | 0.2 |
| 39 | readme | `pip install tox` | 0 | 2.6 |
