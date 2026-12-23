"""Suicides in May against other months of the same year, Japan 2009-2024. Reads data/; writes v3/results/results.json.
Usage (from the repository root): python -I -B v3/run.py"""
import calendar, json
from pathlib import Path
from importlib.machinery import SourceFileLoader
import numpy as np, pandas as pd
from scipy import optimize, stats
HERE = Path(__file__).resolve().parent; DATA = HERE.parent / "data"
raw = pd.read_csv(DATA / "suicide_monthly_age_sex_cause.csv"); raw = raw[raw.sex == "total"]
assert len(raw) == 192 * 9 and not raw.duplicated(["year", "month", "age_group"]).any()
def series(ages, col): return raw[raw.age_group.isin(ages)].groupby(["year", "month"])[col].sum().unstack()
OVER30 = ["30-39", "40-49", "50-59", "60-69", "70-79", "80_over"]
days = pd.DataFrame({m: {y: calendar.monthrange(y, m)[1] for y in range(2009, 2025)} for m in range(1, 13)})

def compare(t, case, control):
    """Daily suicides in the case months over daily suicides in the control months of the same years; errors clustered by year."""
    d = days.loc[t.index]; y, n = t[case].sum(axis=1).values.astype(float), t[case + control].sum(axis=1).values.astype(float)
    r = (d[case].sum(axis=1) / d[control].sum(axis=1)).values; G = len(t)
    p = lambda b: r * np.exp(b) / (1 + r * np.exp(b)); b = optimize.brentq(lambda b: (y - n * p(b)).sum(), -4, 4); q = p(b)
    se = np.sqrt(((y - n * q) ** 2).sum() * G / (G - 1)) / (n * q * (1 - q)).sum(); h = stats.t.ppf(0.975, G - 1) * se
    return {"ratio": np.exp(b), "ci": [np.exp(b - h), np.exp(b + h)], "p": 2 * stats.t.sf(abs(b / se), G - 1), "se_log": se, "years": G, "case": int(y.sum()), "control": int((n - y).sum())}
def may(t): return {"april_june": compare(t, [5], [4, 6]), "march": compare(t, [5], [3])}
ALL = series(["all"], "total_suicides"); out = {"suicides": int(ALL.values.sum()), "months": int(ALL.size), "years": len(ALL)}
out["all_ages"] = may(ALL); out["month_vs_other_months"] = {m: compare(ALL, [m], [k for k in range(1, 13) if k != m]) for m in range(1, 13)}
out["per_day"] = {m: float((ALL[m].sum() / days[m].sum())) for m in range(1, 13)}
out["may_above_april_june_years"] = int(((ALL[5] / days[5]) > ((ALL[4] + ALL[6]) / (days[4] + days[6]))).sum())
AGES = {"under_20": ["under_20"], "20_29": ["20-29"], "30_over": OVER30}
out["ages"] = {k: {**may(series(v, "total_suicides")), "suicides": int(series(v, "total_suicides").values.sum()), "per_day": {m: float(series(v, "total_suicides")[m].sum() / days[m].sum()) for m in range(1, 13)}} for k, v in AGES.items()}
R = [("work", "all", ["all"]), ("work", "20_29", ["20-29"]), ("school", "all", ["all"]), ("school", "under_20", ["under_20"]), ("school", "20_29", ["20-29"])]
out["reasons"] = {f"{c}_{k}": {**may(series(v, c)), "suicides": int(series(v, c).values.sum())} for c, k, v in R}
out["unknown_reason"] = int(series(["all"], "unknown").values.sum())
out["without_2020_2023"] = may(ALL[~ALL.index.isin(range(2020, 2024))])
out["vital_statistics"] = may(SourceFileLoader("vital", str(HERE / "vital.py")).load_module().monthly(DATA))
(HERE / "results" / "results.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
print("wrote", HERE / "results" / "results.json")
