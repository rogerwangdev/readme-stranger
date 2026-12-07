# csvsum

Summarise sales CSV files by region.

## Setup

```bash
apt-get update && apt-get install -y jq
pip install -r requirements.txt
export CSVSUM_CURRENCY=USD
```

## Usage

Print a table:

```bash
python -m csvsum data/sales.csv
```

You should see a table with one row per region and a `TOTAL` row of `450.00`.

Get just the total as JSON, for scripts:

```bash
python -m csvsum data/sales.csv --json | jq '.total'
```

This prints `450`.
