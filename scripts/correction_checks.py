"""
訂正版（Correction Notice）で足した計算。

公開の分析（analysis.py・sensitivity.py）と同じデータ・同じ関数を使い、本文が引く数字のうち
表に出ていない物を全部ここで出す。

入力: data/suicide_monthly_age_sex_cause.csv, data/population/population_by_age_group_2009_2024.csv,
      data/death_by_cause_sex_month_*.csv（人口動態統計）
出力: output/correction_checks.json（名前 → 値。丸めない）
"""

import calendar
import csv
import json
import re
import warnings

import numpy as np
import statsmodels.api as sm
from scipy import stats
from statsmodels.discrete.discrete_model import NegativeBinomial
from statsmodels.stats.multitest import multipletests

import analysis as an
import sensitivity as se

MAR, APR, MAY, DEC = 3, 4, 5, 12
AGES = ["under_20", "20-29", "30-39", "40-49", "50-59", "60-69", "70-79", "80_over"]
CAUSES = ["work", "school", "health", "family", "economic", "relationship"]
ERAS = {"2009_2014": (2009, 2014), "2015_2019": (2015, 2019), "2020_2024": (2020, 2024)}
CODING_CHANGE = 2022   # 原因・動機の数え方が変わった年
FINAL_FROM = 2018      # ここから確定値（2017年までは暫定値）
Z = 1.96


def estimate(b, se_, p):
    return {"irr": np.exp(b), "lo": np.exp(b - Z * se_), "hi": np.exp(b + Z * se_), "p": p}


def put(out, key, est):
    for k, v in est.items():
        out[f"{key}.{k}"] = float(v)


def from_fit(fit):
    """analysis.py・sensitivity.py の関数が返す (IRR, 下, 上, P)"""
    return dict(zip(("irr", "lo", "hi", "p"), fit))


def arrays(panel):
    y = np.array([p["count"] for p in panel], float)
    offset = np.log([p["population"] / 12 for p in panel])
    year = np.array([p["year"] for p in panel])
    month = np.array([p["month"] for p in panel])
    return y, offset, year, month


def month_dummies(month, months):
    return np.array([[m == k for k in months] for m in month], float)


def year_part(year, kind):
    if kind == "line":
        return (year - 2009)[:, None].astype(float)
    if kind == "step":
        return np.c_[year - 2009, year >= CODING_CHANGE].astype(float)
    return np.array([[y == k for k in range(2010, 2025)] for y in year], float)


def nb2(y, X, offset):
    """負の二項回帰（NB2）。ポアソン回帰の係数から始め、いちばん尤度の高い当てはめを返す"""
    start = sm.GLM(y, X, family=sm.families.Poisson(), offset=offset).fit().params
    best = None
    for alpha in (0.02, 0.005, 0.001):
        r = NegativeBinomial(y, X, offset=offset).fit(
            disp=0, maxiter=3000, method="bfgs", gtol=1e-6, start_params=np.r_[start, alpha])
        if np.all(np.isfinite(r.bse)) and (best is None or r.llf > best.llf):
            best = r
    return best


def design(panel, kind="line"):
    y, offset, year, month = arrays(panel)
    X = np.c_[np.ones(len(y)), month_dummies(month, range(1, 12)), year_part(year, kind)]
    return y, X, offset


# ---------------------------------------------------------------- 記述

def describe(out, rows, pop):
    panel = an.build_panel(rows, pop)
    y, offset, year, month = arrays(panel)
    rate = y / np.exp(offset)
    out["month_sd"] = y.std(ddof=1)
    out["var_to_mean"] = y.var(ddof=1) / y.mean()
    for v in (2009, 2024):
        out[f"annual.{v}"] = int(y[year == v].sum())
    years = range(2009, 2025)
    low = [int(month[year == v][np.argmin(rate[year == v])]) for v in years]
    out["years_december_lowest"] = sum(m == DEC for m in low)
    out["years_may_top2"] = sum(
        int(MAY in month[year == v][np.argsort(-rate[year == v])[:2]]) for v in years)
    total = int(y.sum())
    out["total"], out["month_mean"] = total, y.mean()
    for a in AGES:
        out[f"age_n.{a}"] = sum(p["count"] for p in an.build_panel(rows, pop, a))
    out["age_unspecified"] = total - sum(out[f"age_n.{a}"] for a in AGES)
    out["age_unspecified_pct"] = 100 * out["age_unspecified"] / total
    everyone = [r for r in rows if r["age_group"] == "all" and r["sex"] == "total"]
    for c in CAUSES + ["unknown", "other"]:
        out[f"cause.{c}.n"] = sum(int(r[c]) for r in everyone)
    out["cause.unknown.pct"] = 100 * out["cause.unknown.n"] / total
    for v in (2021, 2022):
        R = [r for r in everyone if int(r["year"]) == v]
        out[f"cause.unknown.pct.{v}"] = 100 * sum(int(r["unknown"]) for r in R) / sum(
            int(r["total_suicides"]) for r in R)
    y, X, offset = design(panel)
    poisson = sm.GLM(y, X, family=sm.families.Poisson(), offset=offset).fit()
    lr = 2 * (nb2(y, X, offset).llf - poisson.llf)
    out["overdispersion_lr.p"] = stats.chi2.sf(lr, 1) / 2


def vital_statistics():
    """{(年, 月): 人口動態統計の自殺の数}"""
    out = {}
    for path in sorted(an.DATA_DIR.glob("death_by_cause_sex_month_*.csv")):
        v = int(re.search(r"(\d{4})\.csv$", path.name).group(1))
        with open(path, encoding="utf-8") as f:
            rec = next(r for r in csv.reader(f)
                       if len(r) > 14 and "自殺" in r[0] and r[1].strip() == "総数")
        out.update({(v, m): int(x) for m, x in enumerate(rec[3:15], 1)})
    return out


def december(out, rows, pop):
    """人口動態統計との差と、2018年からの12月の数え足りなさを補ったときの5月のIRR"""
    panel, vital = an.build_panel(rows, pop), vital_statistics()
    ours = {(p["year"], p["month"]): p["count"] for p in panel}
    out["vital.max_abs_pct"] = max(abs(ours[k] - v) / v * 100 for k, v in vital.items())

    def ratio(years, months):
        ks = [(y, m) for y in years for m in months]
        return 100 * sum(ours[k] for k in ks) / sum(vital[k] for k in ks)

    final = range(FINAL_FROM, 2025)
    out["vital.ratio.2015_2017"] = ratio(range(2015, FINAL_FROM), range(1, 13))
    out["vital.ratio.jan_oct.2018_2024"] = ratio(final, range(1, 11))
    out["vital.ratio.dec.2018_2024"] = ratio(final, [DEC])
    fixed = [dict(p, count=round(vital[(p["year"], DEC)] * ratio([p["year"]], range(1, 11)) / 100))
             if p["month"] == DEC and p["year"] >= FINAL_FROM else p for p in panel]
    put(out, "dec_completed.all", from_fit(an.fit_nb_regression(fixed)[MAY]))
    for name, (a, b) in ERAS.items():
        part = [p for p in fixed if a <= p["year"] <= b]
        put(out, f"dec_completed.{name}", from_fit(se.fit_nb_may_irr(part)))


# ---------------------------------------------------------------- 5月と3月

def spring_fits(panel):
    s = [p for p in panel if p["month"] in (MAR, APR, MAY)]
    y, offset, year, month = arrays(s)
    X = np.c_[np.ones(len(y)), month_dummies(month, (APR, MAY)), year - 2009]
    glm = sm.GLM(y, X, family=sm.families.Poisson(), offset=offset)
    fits = {"poisson": glm.fit(), "nb": nb2(y, X, offset),
            "hac": glm.fit(cov_type="HAC", cov_kwds={"maxlags": 12})}
    return {f"{n}.{name}": estimate(f.params[i], f.bse[i], f.pvalues[i])
            for n, f in fits.items() for i, name in ((1, "apr"), (2, "may"))}


def spring(out, rows, pop):
    for k, v in spring_fits(an.build_panel(rows, pop)).items():
        put(out, f"spring.{k}", v)
    by_age = {a: spring_fits(an.build_panel(rows, pop, a))["nb.may"] for a in AGES}
    q = multipletests([by_age[a]["p"] for a in AGES], .05, "fdr_bh")[1]
    for a, v in zip(AGES, q):
        put(out, f"spring_age.{a}", dict(by_age[a], q=v))
    for a in ("all", "20-29"):
        put(out, f"spring_work.{a}", spring_fits(an.build_cause_panel(rows, "work", a))["nb.may"])
    put(out, "spring_school.all", spring_fits(an.build_cause_panel(rows, "school", "all"))["nb.may"])


def days(out, rows, pop):
    """月の日数の違いを入れる（人口×日数を分母にする）"""
    panel = []
    for p in an.build_panel(rows, pop):
        n = calendar.monthrange(p["year"], p["month"])[1]
        total = 366 if calendar.isleap(p["year"]) else 365
        panel.append(dict(p, population=p["population"] * 12 * n / total))
    put(out, "days.feb", from_fit(an.fit_nb_regression(panel)[2]))
    put(out, "days.may", from_fit(an.fit_nb_regression(panel)[MAY]))
    put(out, "days.apr_vs_mar", spring_fits(panel)["nb.apr"])


# ---------------------------------------------------------------- 12月を基準に選んだこと

def reference(out, rows, pop):
    """12月は同じデータで最低だから選んだ。選んだことを入れたP（スチューデント化範囲）"""
    y, offset, year, month = arrays(an.build_panel(rows, pop))
    X = np.c_[month_dummies(month, range(1, 13)), year - 2009]
    r = nb2(y, X, offset)
    b, V = np.asarray(r.params)[:12], np.asarray(r.cov_params())[:12, :12]
    ps = []
    for m in range(11):
        sd = np.sqrt(V[m, m] + V[11, 11] - 2 * V[m, 11])
        ps.append(stats.studentized_range.sf(np.sqrt(2) * abs(b[m] - b[11]) / sd, 12, 10000))
    out["reference.n_significant"] = int(sum(p < .05 for p in ps))
    out["reference.feb.p"], out["reference.nov.p"] = ps[1], ps[10]


# ---------------------------------------------------------------- 年齢の差

def by_age(rows, pop, column="total_suicides"):
    """8つの年齢群 × 192か月の数と人口。年と月も返す"""
    cell = {(int(r["year"]), int(r["month"]), r["age_group"]): int(r[column]) for r in rows if r["sex"] == "total"}
    ym = [(v, m) for v in range(2009, 2025) for m in range(1, 13)]
    y = np.array([[cell[(v, m, a)] for v, m in ym] for a in AGES], float)
    people = np.array([[pop[(v, an.AGE_MAP[a])] for v, _ in ym] for a in AGES])
    return y, people, *np.array(ym).T


def share_ratio(y, people, year, month, kind):
    """
    2つの群（y・people の1行目と2行目）の5月のIRRの比（1行目÷2行目）。同じ月の中の割合の準二項なので、
    2つの群が同じ月に一緒に増減する分は打ち消し合う
    """
    X = np.c_[np.ones(len(year)), month_dummies(month, range(1, 12)), year_part(year, kind)]
    f = sm.GLM(y.T, X, family=sm.families.Binomial(), offset=np.log(people[0] / people[1])).fit()
    n, q = y.sum(0), f.fittedvalues
    dispersion = np.sum((y[0] - n * q) ** 2 / (n * q * (1 - q))) / f.df_resid
    s = f.bse[MAY] * np.sqrt(dispersion)
    return estimate(f.params[MAY], s, 2 * stats.norm.sf(abs(f.params[MAY] / s)))


def equal_may(y, people, year, month, kind):
    """
    年齢群（y・people の行）の5月のIRRが全部等しいかの検定のP（カイ二乗）。192か月それぞれの項（全部の群に
    共通の増減）と、群ごとの年と月の項を入れた準ポアソン。share_ratio を3つ以上の群にした形
    """
    groups, months = y.shape
    own = np.c_[np.ones(months), month_dummies(month, range(1, 12)), year_part(year, kind)]
    width = own.shape[1]
    X = np.zeros((groups * months, months + (groups - 1) * width))
    X[:, :months] = np.tile(np.eye(months), (groups, 1))
    L = np.zeros((groups - 1, X.shape[1]))
    for g in range(1, groups):
        first = months + (g - 1) * width
        X[g * months:(g + 1) * months, first:first + width] = own
        L[g - 1, first + MAY] = 1
    f = sm.GLM(y.ravel(), X, family=sm.families.Poisson(), offset=np.log(people.ravel())).fit(scale="X2")
    return float(f.wald_test(L, use_f=False, scalar=True).pvalue)


def equal_may_independent(rows, pop, kind):
    """
    年齢群を互いに独立と見た検定のP（群ごとの負の二項回帰の5月の係数と標準誤差から。カイ二乗・自由度7）。
    訂正版の下書きで使った形。群どうしが一緒に増減する分を入れていないので、差を見つけにくい
    """
    fits = [nb2(*design(an.build_panel(rows, pop, a), kind)) for a in AGES]
    b, w = np.array([f.params[MAY] for f in fits]), np.array([f.bse[MAY] ** -2 for f in fits])
    return float(stats.chi2.sf(np.sum(w * (b - np.sum(w * b) / np.sum(w)) ** 2), len(b) - 1))


def equal_may_independent_quasi(rows, pop, kind):
    """同じく独立と見た検定のP。8つの年齢群を1つの準ポアソン（散らばりの倍率は共通）にまとめた形。これも下書きで使った"""
    parts = [design(an.build_panel(rows, pop, a), kind) for a in AGES]
    n, k = parts[0][1].shape
    X, L = np.zeros((len(AGES) * n, len(AGES) * k)), np.zeros((len(AGES) - 1, len(AGES) * k))
    for g, (_, own, _) in enumerate(parts):
        X[g * n:(g + 1) * n, g * k:(g + 1) * k] = own
        if g:
            L[g - 1, MAY], L[g - 1, g * k + MAY] = -1, 1
    f = sm.GLM(np.concatenate([q[0] for q in parts]), X, family=sm.families.Poisson(),
               offset=np.concatenate([q[2] for q in parts])).fit(scale="X2")
    return float(f.wald_test(L, use_f=False, scalar=True).pvalue)


def age_difference(out, rows, pop):
    """年齢の差（年ごとの項と、年のまっすぐな傾き）と、切り方を変えたときの20〜29歳の順位"""
    y, people, year, month = by_age(rows, pop)
    keep = [i for i, a in enumerate(AGES) if a != "70-79"]
    young = AGES.index("20-29")
    two = [np.array([v[young], np.delete(v, young, 0).sum(0)]) for v in (y, people)]
    for kind, name in (("each", ""), ("line", ".trend")):
        out[f"age_difference{name}.p"] = equal_may(y, people, year, month, kind)
        out[f"age_difference.without_70_79{name}.p"] = equal_may(y[keep], people[keep], year, month, kind)
        put(out, f"age_vs_others.20-29{name}", share_ratio(*two, year, month, kind))
        out[f"age_difference.independent{name}.p"] = equal_may_independent(rows, pop, kind)
        out[f"age_difference.independent_quasi{name}.p"] = equal_may_independent_quasi(rows, pop, kind)
    cuts = {"excl_covid": dict(exclude_years={2020, 2021, 2022, 2023})}
    cuts.update({name: dict(year_range=v) for name, v in ERAS.items()})
    for name, kw in cuts.items():
        irr = {a: se.fit_nb_may_irr(se.build_panel(rows, pop, a, **kw))[0] for a in AGES}
        out[f"age_rank_from_lowest.20-29.{name}"] = sorted(irr, key=irr.get).index("20-29") + 1
        for a in AGES:
            out[f"age_cut.{name}.{a}.irr"] = irr[a]


# ---------------------------------------------------------------- 原因

def work_by_age(out, rows, pop):
    """勤務の自殺の5月と12月の比を、20〜29歳と30歳以上で比べる（年ごとの項と、年のまっすぐな傾き）"""
    y, people, year, month = by_age(rows, pop, "work")
    out["work_under_20.n"] = int(y[AGES.index("under_20")].sum())
    put(out, "work_under_20", from_fit(an.fit_nb_regression(an.build_cause_panel(rows, "work", "under_20"))[MAY]))
    young = AGES.index("20-29")
    two = [np.array([v[young], v[young + 1:].sum(0)]) for v in (y, people)]
    put(out, "work_young_vs_older", share_ratio(*two, year, month, "each"))
    put(out, "work_young_vs_older.trend", share_ratio(*two, year, month, "line"))


def identified_cause(out, rows, pop):
    """原因の分かった人の数を分母にした5月のIRR"""
    for age in ("all", "20-29"):
        known = {(int(r["year"]), int(r["month"])): int(r["cause_total"]) for r in rows
                 if r["age_group"] == age and r["sex"] == "total"}
        for c in ("work", "school"):
            panel = [dict(p, population=12.0 * known[(p["year"], p["month"])])
                     for p in an.build_cause_panel(rows, c, age)]
            put(out, f"identified.{age}.{c}", from_fit(an.fit_nb_regression(panel)[MAY]))


def coding_change(out, rows):
    """原因別のモデルに、2022年の段差か、年ごとの項を入れる（BHは6つの原因の中）"""
    for kind in ("line", "step", "each"):
        for age in ("all", "20-29"):
            est = {}
            for c in CAUSES:
                r = nb2(*design(an.build_cause_panel(rows, c, age), kind))
                est[c] = estimate(r.params[MAY], r.bse[MAY], r.pvalues[MAY])
            q = multipletests([est[c]["p"] for c in CAUSES], .05, "fdr_bh")[1]
            for c, v in zip(CAUSES, q):
                put(out, f"coding.{kind}.{age}.{c}", dict(est[c], q=v))


def main():
    warnings.filterwarnings("ignore")
    rows, pop = an.load_data()
    out = {}
    describe(out, rows, pop)
    december(out, rows, pop)
    spring(out, rows, pop)
    days(out, rows, pop)
    reference(out, rows, pop)
    age_difference(out, rows, pop)
    work_by_age(out, rows, pop)
    identified_cause(out, rows, pop)
    coding_change(out, rows)
    bad = [k for k, v in out.items() if not np.isfinite(v)]
    if bad:
        raise SystemExit(f"[ERROR] 値が数でない: {bad}")
    with open(an.OUTPUT_DIR / "correction_checks.json", "w", encoding="utf-8") as f:
        json.dump({k: v if isinstance(v, int) else float(v) for k, v in out.items()}, f, indent=1)
        f.write("\n")
    print(f"[OK] correction_checks.json ({len(out)} values)")


if __name__ == "__main__":
    main()
