"""Table and figure of the paper from results/results.json. Usage (from the repository root): python -I -B v3/report.py"""
import calendar, json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = Path(__file__).resolve().parent / "results"; D = json.loads((R / "results.json").read_text())
def table(name, head, rows): (R / name).write_text("\n".join("| " + " | ".join(r) + " |" for r in [head, ["---"] * len(head)] + rows) + "\n")
def ci(r): return "%.2f (%.2f to %.2f)" % (r["ratio"], *r["ci"])
ROWS = [("All ages", D["all_ages"], D["suicides"]), ("Under 20", D["ages"]["under_20"], None), ("20 to 29", D["ages"]["20_29"], None), ("30 or older", D["ages"]["30_over"], None),
        ("Work problems, all ages", D["reasons"]["work_all"], None), ("Work problems, 20 to 29", D["reasons"]["work_20_29"], None), ("School problems, all ages", D["reasons"]["school_all"], None),
        ("School problems, under 20", D["reasons"]["school_under_20"], None), ("School problems, 20 to 29", D["reasons"]["school_20_29"], None)]
table("table1.md", ["Suicides", "Number", "In May", "May against March (95% CI)", "May against April (95% CI)", "May against June (95% CI)"],
      [[n, format(t or r["suicides"], ","), format(r["march"]["case"], ","), ci(r["march"]), ci(r["april"]), ci(r["june"])] for n, r, t in ROWS])
table("table2.md", ["Item", "Earlier versions or plan", "This version", "When and why"],
      [["Model", "Negative binomial regression in the earlier versions", "Conditional Poisson regression within years", "Before"],
       ["Groups", "Eight age groups and six kinds of problems in the earlier versions, with correction for multiple tests", "Three age groups and two kinds of problems, without correction", "Before"],
       ["Reference month", "December, and March in a separate model, in the earlier versions", "March, April and June", "Before. From 2018 the December counts are low relative to the Vital Statistics"],
       ["April and June", "Planned: added together, %s" % ci(D["all_ages"]["april_june"]), "Compared separately", "After. Only June was clearly lower than May"],
       ["May against the other eleven months", "Planned: %s" % ci(D["month_vs_other_months"]["5"]), "Left out", "After. The other months include December"],
       ["Difference between ages in suicides linked to work problems", "11 December 2026: a larger rise from December to May at ages 20 to 29 than at 30 or older in one of two models (P = 0.02 and 0.052)", "Not tested", "Before. This version compares months, not ages"]])
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False}); fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7))
for ax, (name, v) in zip(axes, [("All ages", D["per_day"]), ("Under 20", D["ages"]["under_20"]["per_day"]), ("20 to 29", D["ages"]["20_29"]["per_day"])]):
    y = [v[str(m)] for m in range(1, 13)]; ax.plot(range(1, 13), y, "-", color="0.6", lw=1); ax.plot(range(1, 13), y, "o", color="0.45", ms=4); ax.plot(5, y[4], "o", color="#c0502d", ms=7)
    ax.set_ylim(0, max(y) * 1.15); ax.set_xticks(range(1, 13), [calendar.month_abbr[m][0] for m in range(1, 13)]); ax.set_title(name, loc="left", fontsize=9)
axes[0].set_ylabel("Suicides per day"); fig.tight_layout(); fig.savefig(R / "figure1.png", dpi=200)
