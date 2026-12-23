"""Suicides by month from the Vital Statistics tables (deaths by cause, sex and month), 2015-2024."""
import csv
from pathlib import Path
import pandas as pd
def monthly(folder):
    rows = {}
    for f in sorted(Path(folder).glob("death_by_cause_sex_month_*.csv")):
        blob = f.read_bytes()
        try: text = blob.decode("utf-8-sig")
        except UnicodeDecodeError: text = blob.decode("cp932")
        lines = [r for r in csv.reader(text.splitlines()) if r and "自殺" in r[0]]
        cells = lines[0]; i = cells.index("総数"); v = [int(x.replace(",", "")) for x in cells[i + 1:i + 14]]
        assert v[0] == sum(v[1:]), f  # the year equals the sum of the months
        rows[int(f.stem[-4:])] = dict(zip(range(1, 13), v[1:]))
    return pd.DataFrame(rows).T
