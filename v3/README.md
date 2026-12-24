# v3: analysis of the rewritten version

This folder holds the analysis and the paper of the present version. The scripts, tables and figures outside `v3/`, and
`manuscript.md` at the top of the repository, belong to the earlier versions. The data in `data/` are used by all versions.

## Run

From the repository root, with Python 3.14 and the packages in `v3/requirements.txt`:

```
python -I -B v3/run.py &&
python -I -B v3/report.py &&
python -I v3/paper/build.py
```

`run.py` writes `results/results.json`. `report.py` makes the tables and the figure. `paper/build.py` fills the numbers into
`paper/template.md` and writes the manuscript and its PDF.

## Data

- `data/suicide_monthly_age_sex_cause.csv`: suicides by month, age group and linked problem, read from the monthly tables of the
  [Ministry of Health, Labour and Welfare](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000140901.html) (national table by
  date of suicide). `all` includes persons of unknown age.
- `data/death_by_cause_sex_month_2015.csv` to `_2024.csv`: deaths by cause and month from the Vital Statistics, read by `vital.py`.
