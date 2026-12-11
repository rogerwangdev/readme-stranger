# readme-stranger report: `https://github.com/hugovk/pypistats`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.5, 35 commands)

Installation from PyPI and the main CLI/programmatic examples worked. The README has a few runnable examples that failed on a fresh machine: historical date examples are now outside the API retention window, and the pandas chart examples need an extra plotting dependency plus one code fix.

## Findings

### 1. ❌ The Python 3 chart example groups with integer `3`, but the DataFrame's `category` values are strings, so the example raises `KeyError`. Using the string key `"3"` works.
- **Category:** `wrong_command`  **README step:** NumPy and pandas / Show Python 3 downloads over time
- **Fix:** Change the README code from `data.groupby("category").get_group(3).sort_values("date")` to `data.groupby("category").get_group("3").sort_values("date")`.

```
Command: `python /tmp/pypistats_chart_python3.py`
Error: `KeyError: 3`
Inspection showed: `category       str` and categories `['3', 'null', '2', 'Total']`. Workaround used: change `get_group(3)` to `get_group("3")`.
```

### 2. ⚠️ The historical month/date examples are presented as shell commands, but several no longer run because the API only serves the last 180 days. The README notes they were equivalent in May 2019, but a newcomer running the code block today gets errors rather than a working example.
- **Category:** `wrong_command`  **README step:** Example command-line use / Equivalent month and date range commands
- **Fix:** Do not put stale historical dates in runnable shell code blocks, or replace them with examples guaranteed to be within the 180-day window. For example, keep the May 2019 equivalence as prose, or add a note such as “historical illustration only; these exact commands may fail after 180 days.”

```
Command: `pypistats python_major pip --month 2019-04`
Error: `ValueError: Requested end date (2019-04-30) is before earliest available data (2026-06-13), because data is only available for 180 days.`
Similar failures occurred for `--month april`, `--month apr`, and the December/January date-range examples.
```

### 3. ⚠️ After following the README's optional extras install for NumPy and pandas, the first pandas chart example failed because matplotlib was not installed. Pandas requires a plotting backend for `data.plot(...)`, and `pypistats[numpy,pandas]` does not install one.
- **Category:** `missing_dependency`  **README step:** NumPy and pandas / create charts with pandas
- **Fix:** Before the chart examples, add an explicit dependency step such as `pip install matplotlib` (or include/use an extra that installs a plotting backend), e.g. “For the chart examples, also install matplotlib: `pip install matplotlib`.”

```
Command: `python /tmp/pypistats_chart_overall.py`
Error: `ImportError: matplotlib is required for plotting when the default backend "matplotlib" is selected.`
Workaround used: `pip install matplotlib`, after which the chart example ran.
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `pip install matplotlib`  (during: NumPy and pandas / chart examples need plotting backend; exit 0)
- `python /tmp/pypistats_chart_overall.py`  (during: NumPy and pandas / rerun chart example after installing matplotlib; exit 0)
- `perl -0pi -e 's/get_group\(3\)/get_group("3")/' /tmp/pypistats_chart_python3.py`  (during: NumPy and pandas / fix Python major chart group key; exit 0)
- `python /tmp/pypistats_chart_python3.py`  (during: NumPy and pandas / rerun Python 3 chart example with string group key; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls` | 0 | 0.3 |
| 2 | inspect | `command -v pip pipx uv conda npm \|\| true` | 0 | 0.3 |
| 3 | readme | `python3 -m pip install --upgrade pypistats` | 0 | 3.5 |
| 4 | readme | `pypistats --help` | 0 | 0.3 |
| 5 | readme | `pypistats recent --help` | 0 | 0.3 |
| 6 | readme | `pypistats recent pillow` | 0 | 0.5 |
| 7 | readme | `pypistats python_minor --help` | 0 | 0.3 |
| 8 | readme | `pypistats python_minor pillow --last-month` | 0 | 0.5 |
| 9 | readme | `pypistats python_minor pillow --last-month --format md` | 0 | 0.4 |
| 10 | readme | `pypistats python_major pip --last-month` | 0 | 0.5 |
| 11 | readme | `pypistats python_major pip --month april` | 1 | 0.3 |
| 12 | readme | `pypistats python_major pip --month apr` | 1 | 0.3 |
| 13 | readme | `pypistats python_major pip --month 2019-04` | 1 | 0.3 |
| 14 | readme | `pypistats python_major pip --start-date december --end-date january` | 1 | 0.3 |
| 15 | readme | `pypistats python_major pip --start-date dec      --end-date jan` | 1 | 0.3 |
| 16 | readme | `pypistats python_major pip --start-date 2018-12  --end-date 2019-01` | 1 | 0.3 |
| 17 | readme | `pypistats recent .` | 0 | 0.6 |
| 18 | readme | `pypistats recent ../Pillow` | 0 | 0.3 |
| 19 | readme | `pypistats python_minor pillow --daily --last-month --sort date --version 3.14` | 0 | 0.5 |
| 20 | readme | `cat > /tmp/pypistats_programmatic.py <<'PY' import pypistats from pprint import pprint  # Call the API print(pypistats.r` | 0 | 0.2 |
| 21 | readme | `python /tmp/pypistats_programmatic.py` | 0 | 1.1 |
| 22 | readme | `pip install --upgrade "pypistats[numpy,pandas]"` | 0 | 12.5 |
| 23 | readme | `cat > /tmp/pypistats_numpy.py <<'PY' import pypistats numpy_array = pypistats.overall("pyvista", total="daily", format="` | 0 | 0.2 |
| 24 | readme | `python /tmp/pypistats_numpy.py` | 0 | 0.7 |
| 25 | readme | `cat > /tmp/pypistats_pandas.py <<'PY' import pypistats pandas_dataframe = pypistats.overall("pyvista", total="daily", fo` | 0 | 0.2 |
| 26 | readme | `python /tmp/pypistats_pandas.py` | 0 | 0.7 |
| 27 | readme | `cat > /tmp/pypistats_chart_overall.py <<'PY' # Show overall downloads over time, excluding mirrors import pypistats data` | 0 | 0.2 |
| 28 | readme | `python /tmp/pypistats_chart_overall.py` | 1 | 0.7 |
| 29 | workaround | `pip install matplotlib` | 0 | 7.9 |
| 30 | workaround | `python /tmp/pypistats_chart_overall.py` | 0 | 1.4 |
| 31 | readme | `cat > /tmp/pypistats_chart_python3.py <<'PY' # Show Python 3 downloads over time import pypistats data = pypistats.pytho` | 0 | 0.2 |
| 32 | readme | `python /tmp/pypistats_chart_python3.py` | 1 | 0.7 |
| 33 | inspect | `python - <<'PY' import pypistats data = pypistats.python_major('pillow', total='daily', format='pandas') print(data.dtyp` | 0 | 0.6 |
| 34 | workaround | `perl -0pi -e 's/get_group\(3\)/get_group("3")/' /tmp/pypistats_chart_python3.py` | 0 | 0.3 |
| 35 | workaround | `python /tmp/pypistats_chart_python3.py` | 0 | 1.1 |
