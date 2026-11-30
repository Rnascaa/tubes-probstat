"""Hitung inferensi, periksa hasil, dan ekspor angka untuk laporan dan gambar."""

from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
from scipy import special, stats
import statsmodels
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan, linear_reset


BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data/data_bersih_anonim.csv"
DESCRIPTIVE = BASE.parent / "hasil/statistika_deskriptif.json"
OUTPUT = BASE / "hasil"
ID = "ID Responden"
LEVELS = [(90, 0.10), (95, 0.05), (99, 0.01)]
BENCHMARK = 14
BOOTSTRAP_DRAWS = 20_000
SEED = 20261201


def check_close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=1e-10, atol=1e-13)


def estimates(data, summary):
    n = len(data)
    df = n - 1
    indexes = np.random.default_rng(SEED).integers(0, n, size=(BOOTSTRAP_DRAWS, n))
    rows = []
    for name in ["X", "Y"]:
        values = data[name].to_numpy()
        mean, variance = values.mean(), values.var(ddof=1)
        check_close([mean, variance], [summary[name]["mean"], summary[name]["variansi_sampel"]])
        se = np.sqrt(variance / n)
        variance_draws = values[indexes].var(axis=1, ddof=1)
        for level, alpha in LEVELS[:2]:
            z = stats.norm.isf(alpha / 2)
            t = stats.t.isf(alpha / 2, df)
            q_low = stats.chi2.ppf(alpha / 2, df)
            q_high = stats.chi2.isf(alpha / 2, df)
            e_z, e_t = z * se, t * se
            pivot = df * variance
            ci_z = (mean - e_z, mean + e_z)
            ci_t = (mean - e_t, mean + e_t)
            ci_chi = (pivot / q_high, pivot / q_low)
            ci_boot = np.quantile(variance_draws, [alpha / 2, 1 - alpha / 2]).tolist()
            check_close(ci_z, stats.norm.interval(1 - alpha, loc=mean, scale=se))
            check_close(ci_t, stats.t.interval(1 - alpha, df, loc=mean, scale=se))
            check_close(special.gammainc(df / 2, np.array([q_low, q_high]) / 2),
                        [alpha / 2, 1 - alpha / 2])
            rows.append(dict(variable=name, level=level, alpha=alpha, df=df,
                             mean=mean, se=se, z=z, t=t, e_z=e_z, e_t=e_t,
                             ci_z=ci_z, ci_t=ci_t, q_low=q_low, q_high=q_high,
                             pivot=pivot, ci_chi=ci_chi, ci_boot=ci_boot))
    return rows


def mean_tests(y):
    df = len(y) - 1
    se = y.std(ddof=1) / np.sqrt(len(y))
    statistic = (y.mean() - BENCHMARK) / se
    rows = []
    for direction, alternative in [("kiri", "less"), ("kanan", "greater"), ("dua", "two-sided")]:
        reference = stats.ttest_1samp(y, BENCHMARK, alternative=alternative)
        p_left = stats.t.cdf(statistic, df)
        p_right = stats.t.sf(statistic, df)
        p_value = {"kiri": p_left, "kanan": p_right, "dua": 2 * min(p_left, p_right)}[direction]
        check_close([statistic, p_value, df], [reference.statistic, reference.pvalue, reference.df])
        for level, alpha in LEVELS:
            low = stats.t.ppf(alpha, df) if direction == "kiri" else None
            high = stats.t.isf(alpha, df) if direction == "kanan" else None
            if direction == "dua":
                high = stats.t.isf(alpha / 2, df)
                low = -high
            reject = ((low is not None and statistic < low)
                      or (high is not None and statistic > high))
            if reject != (p_value < alpha):
                raise ValueError("Keputusan uji rata-rata tidak konsisten.")
            rows.append(dict(direction=direction, level=level, alpha=alpha, benchmark=BENCHMARK,
                             statistic=statistic, df=df, p_value=p_value, low=low, high=high,
                             reject=reject))
    return rows


def group_tests(data):
    median = data["X"].median()
    group = (data["X"] > median).astype(int) + 1
    first, second = (data.loc[group.eq(index), "Y"] for index in (1, 2))
    groups = []
    for index, values in enumerate((first, second), 1):
        x_group = data.loc[values.index, "X"]
        n, total, squares = len(values), values.sum(), values @ values
        variance = values.var(ddof=1)
        check_close(variance, (squares - total**2 / n) / (n - 1))
        groups.append(dict(group=index, n=n, x_min=x_group.min(), x_max=x_group.max(),
                           sum_y=total, sum_y2=squares, mean=values.mean(), median=values.median(),
                           variance=variance, sd=values.std(ddof=1),
                           y_min=values.min(), y_max=values.max()))
    if len(first.index.intersection(second.index)) or groups[0]["n"] + groups[1]["n"] != len(data):
        raise ValueError("Pembagian kelompok tidak mencakup data secara eksklusif.")
    df1, df2 = len(first) - 1, len(second) - 1
    ratio = groups[0]["variance"] / groups[1]["variance"]
    left, right = stats.f.cdf(ratio, df1, df2), stats.f.sf(ratio, df1, df2)
    p_value = 2 * min(left, right)
    check_close(left, special.betainc(df1 / 2, df2 / 2, df1 * ratio / (df1 * ratio + df2)))
    check_close(right, stats.f.cdf(1 / ratio, df2, df1))
    limits = []
    for alpha in (0.05, 0.01):
        requested = stats.f.isf(alpha, df1, df2)
        low = stats.f.ppf(alpha / 2, df1, df2)
        high = stats.f.isf(alpha / 2, df1, df2)
        check_close([stats.f.cdf(low, df1, df2), stats.f.sf(high, df1, df2),
                     stats.f.sf(requested, df1, df2)], [alpha / 2, alpha / 2, alpha])
        reject = ratio < low or ratio > high
        if reject != (p_value < alpha):
            raise ValueError("Keputusan uji F tidak konsisten.")
        limits.append(dict(alpha=alpha, requested=requested, low=low, high=high, reject=reject))
    bf = stats.levene(first, second, center="median")
    anova = stats.f_oneway(abs(first - first.median()), abs(second - second.median()))
    check_close([bf.statistic, bf.pvalue], [anova.statistic, anova.pvalue])
    return group, dict(median=median, groups=groups, df1=df1, df2=df2, ratio=ratio, p_value=p_value,
                       p_left=left, p_right=right, limits=limits, brown_forsythe=dict(
                           statistic=bf.statistic, p_value=bf.pvalue, df1=1, df2=len(data) - 2))


def slope_summary(model):
    return dict(n=int(model.nobs), df=int(model.df_resid), b=model.params[1],
                se=model.bse[1], t=model.tvalues[1], p_value=model.pvalues[1],
                ci=model.conf_int()[1].tolist(), r2=model.rsquared)


def regression(data):
    x, y = data[["X", "Y"]].to_numpy().T
    n = len(x)
    design = sm.add_constant(x)
    model = sm.OLS(y, design).fit()
    robust = model.get_robustcov_results(cov_type="HC3", use_t=True)
    xx, yy, xy = x @ x, y @ y, x @ y
    sxx = xx - x.sum() ** 2 / n
    syy = yy - y.sum() ** 2 / n
    sxy = xy - x.sum() * y.sum() / n
    b = sxy / sxx
    a = y.mean() - b * x.mean()
    r = sxy / np.sqrt(sxx * syy)
    sse = syy - b * sxy
    mse = sse / (n - 2)
    se_b = np.sqrt(mse / sxx)
    statistic = b / se_b
    check_close([a, b, sse, mse, se_b, statistic, r**2],
                [*model.params, model.ssr, model.mse_resid, model.bse[1], model.tvalues[1],
                 model.rsquared])
    reference = stats.linregress(x, y)
    check_close([a, b, r, se_b, model.pvalues[1]],
                [reference.intercept, reference.slope, reference.rvalue, reference.stderr,
                 reference.pvalue])
    check_close(model.pvalues[1], 2 * stats.t.sf(abs(statistic), n - 2))
    critical = stats.t.isf(0.025, n - 2)
    if (abs(statistic) > critical) != (model.pvalues[1] < 0.05):
        raise ValueError("Keputusan uji t koefisien tidak konsisten.")

    influence = model.get_influence()
    cook = influence.cooks_distance[0]
    leverage = influence.hat_matrix_diag
    external = influence.resid_studentized_external
    cook_cutoff = 4 / n
    leverage_cutoff = 2 * design.shape[1] / n
    flagged = cook > cook_cutoff
    largest = int(np.argmax(cook))
    check_close(cook, model.resid**2 * leverage / (2 * mse * (1 - leverage)**2))
    weights = model.resid**2 / (1 - leverage)**2
    bread = np.linalg.inv(design.T @ design)
    hc3_cov = bread @ (design.T @ (weights[:, None] * design)) @ bread
    check_close(robust.bse, np.sqrt(hc3_cov.diagonal()))

    reset = linear_reset(model, power=3, cov_type="HC3", use_f=True)
    bp = het_breuschpagan(model.resid, design, robust=True)
    check_close(bp[0], n * sm.OLS(model.resid**2, design).fit().rsquared)
    diagnostic = dict(
        bp_koenker=dict(statistic=bp[0], p_value=bp[1], df=1),
        reset_hc3=dict(statistic=float(reset.fvalue), p_value=float(reset.pvalue),
                       df1=int(reset.df_num), df2=int(reset.df_denom)),
        cook_cutoff=cook_cutoff, leverage_cutoff=leverage_cutoff, external_cutoff=3,
        cook_max=cook[largest], cook_max_id=data[ID].iat[largest],
        cook_ids=data.loc[flagged, ID].tolist(),
        leverage_ids=data.loc[leverage > leverage_cutoff, ID].tolist(),
        external_ids=data.loc[abs(external) > 3, ID].tolist())
    cases = {"tanpa_cook_maks": np.arange(n) != largest, "tanpa_semua_cook": ~flagged}
    sensitivity = {
        name: slope_summary(sm.OLS(y[keep], design[keep]).fit()
                            .get_robustcov_results(cov_type="HC3", use_t=True))
        for name, keep in cases.items()
    }
    predictions = []
    for scenario, value in [("interpolasi", 14), ("ekstrapolasi", 90)]:
        inside = x.min() < value < x.max()
        predicted = a + b * value
        if inside != (scenario == "interpolasi") or not 0 <= predicted <= 168 - value:
            raise ValueError("Contoh prediksi perlu ditinjau untuk dataset ini.")
        check_close(predicted, model.predict([[1, value]])[0])
        predictions.append(dict(scenario=scenario, x=value, y_hat=predicted))

    coordinates = data.assign(y_hat=model.fittedvalues, residual=model.resid,
                              residual_studentized_external=external, leverage=leverage,
                              cook=cook, cook_flag=flagged)
    theoretical, ordered = stats.probplot(model.resid, dist="norm", fit=False)
    qq = pd.DataFrame(dict(kuantil_normal=theoretical, residual_urut=ordered))
    return dict(sum_x=x.sum(), sum_y=y.sum(), sum_x2=xx, sum_y2=yy, sum_xy=xy,
                sxx=sxx, syy=syy, sxy=sxy, a=a, se_a=model.bse[0], r=r, sse=sse,
                ssr=b * sxy, mse=mse, residual_sd=np.sqrt(mse), critical=critical,
                classical=slope_summary(model), hc3=slope_summary(robust),
                sensitivity=sensitivity, predictions=predictions), diagnostic, coordinates, qq


def histogram(data):
    rows = []
    for name in ["X", "Y"]:
        values = data[name]
        edges = np.arange(0, (int(values.max()) // 10 + 2) * 10, 10)
        frequencies, _ = np.histogram(values, bins=edges)
        manual = pd.cut(values, edges, right=False).value_counts(sort=False)
        np.testing.assert_array_equal(frequencies, manual.to_numpy())
        check_close(frequencies.sum(), len(values))
        rows.extend(dict(variable=name, low=int(lo), high=int(hi), right_closed=bool(last),
                         frequency=int(count), relative=count / len(values))
                    for lo, hi, count, last in zip(edges[:-1], edges[1:], frequencies,
                                                   edges[1:] == edges[-1]))
    return rows


def main():
    data = pd.read_csv(DATA)
    summary = json.loads(DESCRIPTIVE.read_text(encoding="utf-8"))
    if (list(data) != [ID, "X", "Y"] or len(data) < 50 or data.isna().any().any()
            or not data[ID].is_unique or not data[ID].str.fullmatch(r"R\d{3}").all()
            or not data[["X", "Y"]].apply(lambda s: s.between(0, 168)).all().all()):
        raise ValueError("Dataset anonim tidak memenuhi format atau batas validasi.")
    if any(summary[key]["n"] != len(data) for key in ("X", "Y")):
        raise ValueError("Ukuran sampel berbeda dari hasil deskriptif.")

    ci = estimates(data, summary)
    tests = mean_tests(data["Y"])
    group, variance_test = group_tests(data)
    model, diagnostic, coordinates, qq = regression(data)
    diagnostic["shapiro"] = []
    for name, values in {"X": data["X"], "Y": data["Y"], "Y kelompok 1": data.loc[group.eq(1), "Y"],
                         "Y kelompok 2": data.loc[group.eq(2), "Y"],
                         "Residual": coordinates["residual"]}.items():
        result = stats.shapiro(values)
        diagnostic["shapiro"].append(dict(variable=name, n=len(values), w=result.statistic,
                                          p_value=result.pvalue))
    hist = histogram(data)
    result = dict(n=len(data), data_sha256=sha256(DATA.read_bytes()).hexdigest(),
                  versions=dict(numpy=np.__version__, pandas=pd.__version__,
                                scipy=scipy.__version__, statsmodels=statsmodels.__version__),
                  bootstrap=dict(seed=SEED, draws=BOOTSTRAP_DRAWS), estimates=ci, mean_tests=tests,
                  variance_test=variance_test, regression=model, diagnostics=diagnostic,
                  histogram=hist)
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "inferensi.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2, default=lambda x: x.item(),
                   allow_nan=False) + "\n", encoding="utf-8")
    for name, frame in {"interval": pd.DataFrame(ci), "uji_rata_rata": pd.DataFrame(tests),
                        "kelompok": pd.DataFrame(variance_test["groups"]),
                        "titik_f": pd.DataFrame(variance_test["limits"]),
                        "histogram": pd.DataFrame(hist), "koordinat_regresi": coordinates,
                        "qq_residual": qq, "anggota_kelompok": data.assign(kelompok=group)}.items():
        frame.to_csv(OUTPUT / f"{name}.csv", index=False, lineterminator="\n")
    print(f"Analisis dan pemeriksaan numerik lulus untuk {len(data)} pasangan.")


if __name__ == "__main__":
    main()
