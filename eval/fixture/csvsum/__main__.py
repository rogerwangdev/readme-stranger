"""Summarise a CSV of region,amount rows."""
import argparse
import csv
import json
import os
import sys
from collections import defaultdict

from tabulate import tabulate


def main():
    parser = argparse.ArgumentParser(prog="csvsum")
    parser.add_argument("path")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    currency = os.environ.get("CSVSUM_CURRENCY")
    if not currency:
        sys.exit("error: CSVSUM_CURRENCY is not set")

    totals = defaultdict(float)
    with open(args.path, newline="") as f:
        for row in csv.DictReader(f):
            totals[row["region"]] += float(row["amount"])
    total = round(sum(totals.values()), 2)

    if args.json:
        print(json.dumps({"currency": currency, "total": total, "by_region": totals}))
    else:
        rows = sorted(totals.items())
        print(tabulate(rows + [("TOTAL", total)], headers=["region", currency], floatfmt=".2f"))


main()
