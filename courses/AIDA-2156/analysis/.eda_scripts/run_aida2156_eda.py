"""Reproducible AIDA 2156 exploratory analysis."""

from pathlib import Path
import json
from math import erfc, sqrt

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

COURSE = Path(__file__).resolve().parents[2]
PROJECT = COURSE.parents[1]
INPUT = COURSE / "data" / "aida2156_eda_ready_2023.csv"
BOUNDARY = PROJECT / "shared-resources" / "data" / "raw" / "alberta_lga_official.geojson"
OUTPUT = COURSE / "output"
OUTPUT.mkdir(exist_ok=True)
DISEASES = {"Diabetes %": "Diabetes", "Hypertension %": "Hypertension", "COPD %": "COPD", "IHD %": "Ischemic heart disease"}
MEASURES = ["Green %", *DISEASES.keys()]
SEED = 2156
BOOTSTRAPS = 2000


def pearson_stat(x, y):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    return float(np.corrcoef(x, y)[0, 1])


def pvalue_from_r(r, n):
    # Normal approximation is used only as a descriptive screening value.
    z = abs(float(r)) * sqrt(max(n - 2, 1))
    return float(erfc(z / sqrt(2)))


def rank_values(values):
    return pd.Series(values).rank(method="average").to_numpy()


def regression_summary(x, y):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    slope = float(np.cov(x, y, ddof=1)[0, 1] / np.var(x, ddof=1))
    intercept = float(y.mean() - slope * x.mean())
    r = pearson_stat(x, y)
    return slope, intercept, r, r * r, pvalue_from_r(r, len(x))


def add_group(df):
    out = df.copy()
    out["Urban group"] = np.where(out["URBAN"].isin({"METRO", "URBAN"}), "URBAN-DOMINANT", "NON-URBAN-DOMINANT")
    return out


def validate_input(df):
    required = {"LGA Code", "LGA Name", "URBAN", "Year", *MEASURES}
    missing = required.difference(df.columns)
    if missing:
        raise AssertionError(f"Missing required columns: {sorted(missing)}")
    if len(df) != 132 or df["LGA Code"].nunique() != 132:
        raise AssertionError("Expected 132 unique LGA records")
    if df[MEASURES].isna().any().any():
        raise AssertionError("Analysis fields contain missing values")
    if set(df["Year"].astype(int)) != {2023}:
        raise AssertionError("Expected 2023 records only")
    for col in MEASURES:
        if not df[col].between(0, 100).all():
            raise AssertionError(f"Values outside 0-100 range: {col}")


def bootstrap_stat(x, y, statistic, seed=SEED, n=BOOTSTRAPS):
    rng = np.random.default_rng(seed)
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    values = []
    for _ in range(n):
        idx = rng.integers(0, len(x), len(x))
        values.append(statistic(x[idx], y[idx]))
    return float(np.quantile(values, 0.025)), float(np.quantile(values, 0.975))


def slope_stat(x, y):
    return regression_summary(x, y)[0]


def nested_coordinates(value):
    if not value:
        return []
    if isinstance(value[0], (int, float)):
        return [value]
    result = []
    for child in value:
        result.extend(nested_coordinates(child))
    return result


def lga_centroids():
    source = json.loads(BOUNDARY.read_text(encoding="utf-8"))
    result = {}
    for feature in source["features"]:
        points = nested_coordinates(feature["geometry"]["coordinates"])
        result[feature["properties"]["LOCAL_CODE"]] = (np.mean([p[0] for p in points]), np.mean([p[1] for p in points]))
    return result


def knn_moran(values, coords, k=5):
    arr, xy = np.asarray(values, dtype=float), np.asarray(coords, dtype=float)
    z = arr - arr.mean()
    distances = np.sqrt(((xy[:, None, :] - xy[None, :, :]) ** 2).sum(axis=2))
    np.fill_diagonal(distances, np.inf)
    neighbours = np.argsort(distances, axis=1)[:, :k]
    numerator = sum(z[i] * z[j] for i in range(len(z)) for j in neighbours[i])
    return float(len(z) / (len(z) * k) * numerator / (z**2).sum())


def make_figures(df):
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 3, figsize=(13, 7), constrained_layout=True)
    for ax, measure in zip(axes.flat, MEASURES):
        ax.hist(df[measure], bins=16, color="#2d6a4f", edgecolor="white")
        ax.set_title(measure)
        ax.set_xlabel("Percent")
        ax.set_ylabel("Number of LGAs")
    for ax in axes.flat[len(MEASURES):]:
        ax.axis("off")
    fig.suptitle("Distributions of greenness and chronic disease prevalence")
    fig.savefig(OUTPUT / "eda_distributions.png", dpi=220, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(12, 9), constrained_layout=True)
    colours = {"URBAN-DOMINANT": "#d95f02", "NON-URBAN-DOMINANT": "#1b9e77"}
    for ax, (disease, label) in zip(axes.flat, DISEASES.items()):
        for group, sub in df.groupby("Urban group"):
            ax.scatter(sub["Green %"], sub[disease], s=42, alpha=0.8, color=colours[group], label=group)
        fit = regression_summary(df["Green %"], df[disease])
        x = np.linspace(df["Green %"].min(), df["Green %"].max(), 100)
        ax.plot(x, fit[1] + fit[0] * x, color="#333333", linewidth=1.5)
        ax.set_title(label)
        ax.set_xlabel("LGA Green %")
        ax.set_ylabel("Age-standardized prevalence rate (%)")
    axes.flat[0].legend(title="Group", fontsize=8)
    fig.suptitle("LGA-level greenness and chronic disease prevalence")
    fig.savefig(OUTPUT / "eda_green_disease_scatterplots.png", dpi=220, bbox_inches="tight")
    plt.close(fig)

    order = df.groupby("URBAN")["Green %"].median().sort_values().index
    fig, ax = plt.subplots(figsize=(10, 5.5))
    data = [df.loc[df["URBAN"] == name, "Green %"] for name in order]
    ax.boxplot(data, tick_labels=order, patch_artist=True, boxprops={"facecolor": "#95d5b2"})
    ax.set_title("Green % across Alberta health LGA classifications")
    ax.set_xlabel("LGA classification")
    ax.set_ylabel("Green %")
    ax.tick_params(axis="x", rotation=35)
    fig.tight_layout()
    fig.savefig(OUTPUT / "eda_green_by_urban_classification.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def main():
    df = add_group(pd.read_csv(INPUT))
    validate_input(df)
    df[MEASURES].describe().T.reset_index().rename(columns={"index": "Measure"}).to_csv(OUTPUT / "eda_descriptive_statistics.csv", index=False)
    df.groupby("Urban group")[MEASURES].agg(["count", "mean", "median", "std", "min", "max"]).round(4).to_csv(OUTPUT / "eda_group_descriptive_statistics.csv")

    association_rows = []
    for disease, label in DISEASES.items():
        x, y = df["Green %"], df[disease]
        fit = regression_summary(x, y)
        p = pearson_stat(x, y)
        s = pearson_stat(rank_values(x), rank_values(y))
        p_lo, p_hi = bootstrap_stat(x, y, pearson_stat, seed=SEED)
        s_lo, s_hi = bootstrap_stat(x, y, slope_stat, seed=SEED + 1)
        association_rows.append({"Outcome": label, "N": len(df), "Pearson r": p, "Pearson p-value": pvalue_from_r(p, len(df)), "Pearson bootstrap 95% low": p_lo, "Pearson bootstrap 95% high": p_hi, "Spearman rho": s, "Spearman p-value": pvalue_from_r(s, len(df)), "Slope per 1 percentage-point Green %": fit[0], "Slope bootstrap 95% low": s_lo, "Slope bootstrap 95% high": s_hi, "Intercept": fit[1], "R-squared": fit[3], "Regression p-value": fit[4]})
    associations = pd.DataFrame(association_rows).round(6)
    associations.to_csv(OUTPUT / "eda_correlation_regression_results.csv", index=False)

    subgroup_rows = []
    for group, sub in df.groupby("Urban group"):
        for disease, label in DISEASES.items():
            p = pearson_stat(sub["Green %"], sub[disease])
            s = pearson_stat(rank_values(sub["Green %"]), rank_values(sub[disease]))
            subgroup_rows.append({"Urban group": group, "N": len(sub), "Outcome": label, "Pearson r": p, "Pearson p-value": pvalue_from_r(p, len(sub)), "Spearman rho": s, "Spearman p-value": pvalue_from_r(s, len(sub))})
    pd.DataFrame(subgroup_rows).round(6).to_csv(OUTPUT / "eda_subgroup_correlation_results.csv", index=False)

    trimmed = df[(df["Green %"] >= df["Green %"].quantile(0.05)) & (df["Green %"] <= df["Green %"].quantile(0.95))]
    specifications = {"Base: all LGAs": df, "Sensitivity: trim 5% Green extremes": trimmed, "Sensitivity: urban-dominant only": df[df["Urban group"] == "URBAN-DOMINANT"], "Sensitivity: non-urban-dominant only": df[df["Urban group"] == "NON-URBAN-DOMINANT"]}
    sensitivity_rows = []
    for spec, sub in specifications.items():
        for disease, label in DISEASES.items():
            p = pearson_stat(sub["Green %"], sub[disease])
            s = pearson_stat(rank_values(sub["Green %"]), rank_values(sub[disease]))
            sensitivity_rows.append({"Specification": spec, "Outcome": label, "N": len(sub), "Pearson r": p, "Pearson p-value": pvalue_from_r(p, len(sub)), "Spearman rho": s, "Spearman p-value": pvalue_from_r(s, len(sub)), "Direction": "positive" if p >= 0 else "negative"})
    pd.DataFrame(sensitivity_rows).round(6).to_csv(OUTPUT / "sensitivity-results.csv", index=False)

    centroids = lga_centroids()
    coords = df["LGA Code"].map(centroids).tolist()
    spatial_rows = []
    for col, label in [("Green %", "Green %"), *DISEASES.items()]:
        spatial_rows.append({"Measure": label, "N": len(df), "K nearest neighbours": 5, "Moran I": knn_moran(df[col], coords), "Interpretation": "diagnostic only; not an adjusted inferential model"})
    pd.DataFrame(spatial_rows).round(6).to_csv(OUTPUT / "spatial-dependence-diagnostics.csv", index=False)

    make_figures(df)
    summary = ["# AIDA 2156 EDA Summary", "", "## Data check", f"- Observations: {len(df)} official LGA-level records.", f"- Missing values in analysis fields: {int(df[MEASURES].isna().sum().sum())}.", "- Study year: 2023.", f"- Urban-dominant LGAs: {(df['Urban group'] == 'URBAN-DOMINANT').sum()}; non-urban-dominant LGAs: {(df['Urban group'] == 'NON-URBAN-DOMINANT').sum()}.", "", "## Main descriptive results", f"- Green % mean={df['Green %'].mean():.2f}, median={df['Green %'].median():.2f}, range={df['Green %'].min():.2f} to {df['Green %'].max():.2f}."]
    for group, sub in df.groupby("Urban group"):
        summary.append(f"- {group}: n={len(sub)}, mean Green %={sub['Green %'].mean():.2f}.")
    summary.extend(["", "## Association results"])
    for _, row in associations.iterrows():
        summary.append(f"- {row['Outcome']}: Pearson r={row['Pearson r']:.3f} (bootstrap 95% CI {row['Pearson bootstrap 95% low']:.3f} to {row['Pearson bootstrap 95% high']:.3f}); Spearman rho={row['Spearman rho']:.3f}.")
    summary.extend(["", "## Sensitivity and uncertainty", "- Bootstrap intervals describe resampling uncertainty under an approximate independent-LGA assumption; they are not population-level causal confidence intervals.", "- `sensitivity-results.csv` compares all LGAs, trimmed Green % extremes, and the two urban-group subsets.", "- `spatial-dependence-diagnostics.csv` reports a 5-nearest-neighbour Moran diagnostic. Nearby LGAs may not be independent, so simple p-values should not be treated as definitive.", "- The many outcomes and subgroup comparisons are exploratory and should not be presented as a single confirmatory test.", "", "## Interpretation limits", "- These are area-level associations and do not show that greenness causes differences in disease prevalence.", "- Green % includes natural and agricultural land and may not represent residents' access to usable green space.", "- Urban and non-urban groups differ in many characteristics beyond greenness."])
    (OUTPUT / "AIDA2156_EDA_summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
