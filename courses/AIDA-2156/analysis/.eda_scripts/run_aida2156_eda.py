from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import linregress, pearsonr, spearmanr


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "aida2156_eda_ready_2023.csv"
OUT = ROOT / "eda_outputs"
OUT.mkdir(exist_ok=True)

DISEASES = {
    "Diabetes %": "Diabetes",
    "Hypertension %": "Hypertension",
    "COPD %": "COPD",
    "IHD %": "Ischemic heart disease",
}


def add_group(df):
    urban_values = {"METRO", "URBAN"}
    df = df.copy()
    df["Urban group"] = df["URBAN"].where(
        df["URBAN"].isin(urban_values), "NON-URBAN-DOMINANT"
    )
    df.loc[df["Urban group"].isin(urban_values), "Urban group"] = "URBAN-DOMINANT"
    return df


def main():
    sns.set_theme(style="whitegrid", context="notebook")
    df = add_group(pd.read_csv(INPUT))

    # Descriptive statistics for the main exposure and outcomes.
    measure_cols = ["Green %", *DISEASES.keys()]
    desc = df[measure_cols].describe().T.reset_index().rename(columns={"index": "Measure"})
    desc.to_csv(OUT / "eda_descriptive_statistics.csv", index=False)

    # Group summaries for the planned exploratory comparison.
    group_desc = (
        df.groupby("Urban group")[measure_cols]
        .agg(["count", "mean", "median", "std", "min", "max"])
        .round(4)
    )
    group_desc.to_csv(OUT / "eda_group_descriptive_statistics.csv")

    # Pearson, Spearman, and simple linear regression for each outcome.
    rows = []
    for disease_col, label in DISEASES.items():
        x = df["Green %"]
        y = df[disease_col]
        pearson_r, pearson_p = pearsonr(x, y)
        spearman_rho, spearman_p = spearmanr(x, y)
        regression = linregress(x, y)
        rows.append(
            {
                "Outcome": label,
                "N": len(df),
                "Pearson r": pearson_r,
                "Pearson p-value": pearson_p,
                "Spearman rho": spearman_rho,
                "Spearman p-value": spearman_p,
                "Slope per 1 percentage-point Green %": regression.slope,
                "Intercept": regression.intercept,
                "R-squared": regression.rvalue**2,
                "Regression p-value": regression.pvalue,
            }
        )
    corr = pd.DataFrame(rows).round(6)
    corr.to_csv(OUT / "eda_correlation_regression_results.csv", index=False)

    # Exploratory correlations within the two planned groups.
    subgroup_rows = []
    for group, sub in df.groupby("Urban group"):
        for disease_col, label in DISEASES.items():
            pearson_r, pearson_p = pearsonr(sub["Green %"], sub[disease_col])
            spearman_rho, spearman_p = spearmanr(sub["Green %"], sub[disease_col])
            subgroup_rows.append(
                {
                    "Urban group": group,
                    "N": len(sub),
                    "Outcome": label,
                    "Pearson r": pearson_r,
                    "Pearson p-value": pearson_p,
                    "Spearman rho": spearman_rho,
                    "Spearman p-value": spearman_p,
                }
            )
    subgroup = pd.DataFrame(subgroup_rows).round(6)
    subgroup.to_csv(OUT / "eda_subgroup_correlation_results.csv", index=False)

    # Distribution figure.
    long = df.melt(
        id_vars=["LGA Code", "Urban group"],
        value_vars=measure_cols,
        var_name="Measure",
        value_name="Value",
    )
    g = sns.FacetGrid(long, col="Measure", col_wrap=3, sharex=False, sharey=False, height=3.2)
    g.map_dataframe(sns.histplot, x="Value", bins=16, color="#2d6a4f")
    g.set_titles("{col_name}")
    g.set_axis_labels("Value", "Number of LGAs")
    g.fig.suptitle("Distributions of greenness and chronic disease prevalence", y=1.03)
    g.fig.tight_layout()
    g.savefig(OUT / "eda_distributions.png", dpi=220, bbox_inches="tight")
    plt.close(g.fig)

    # Scatter plots with simple linear trend lines.
    fig, axes = plt.subplots(2, 2, figsize=(12, 9), constrained_layout=True)
    palette = {"URBAN-DOMINANT": "#d95f02", "NON-URBAN-DOMINANT": "#1b9e77"}
    for ax, (disease_col, label) in zip(axes.flat, DISEASES.items()):
        sns.scatterplot(
            data=df,
            x="Green %",
            y=disease_col,
            hue="Urban group",
            palette=palette,
            s=48,
            alpha=0.82,
            ax=ax,
            legend=ax is axes.flat[0],
        )
        sns.regplot(data=df, x="Green %", y=disease_col, scatter=False, color="#333333", ax=ax)
        ax.set_title(label)
        ax.set_xlabel("LGA Green %")
        ax.set_ylabel("Age-standardized prevalence rate (%)")
    handles, labels = axes.flat[0].get_legend_handles_labels()
    if handles:
        axes.flat[0].legend(handles, labels, title="Group", loc="best")
    fig.suptitle("LGA-level greenness and chronic disease prevalence", fontsize=15)
    fig.savefig(OUT / "eda_green_disease_scatterplots.png", dpi=220, bbox_inches="tight")
    plt.close(fig)

    # Green % by official rural-urban classification.
    fig, ax = plt.subplots(figsize=(10, 5.5))
    order = (
        df.groupby("URBAN")["Green %"]
        .median()
        .sort_values()
        .index
        .tolist()
    )
    sns.boxplot(data=df, x="URBAN", y="Green %", order=order, color="#95d5b2", ax=ax)
    sns.stripplot(data=df, x="URBAN", y="Green %", order=order, color="#1b4332", alpha=0.65, size=4, ax=ax)
    ax.set_title("Green % across Alberta Health LGA classifications")
    ax.set_xlabel("LGA classification")
    ax.set_ylabel("Green %")
    ax.tick_params(axis="x", rotation=35)
    fig.tight_layout()
    fig.savefig(OUT / "eda_green_by_urban_classification.png", dpi=220, bbox_inches="tight")
    plt.close(fig)

    # Compact human-readable summary.
    summary = []
    summary.append("# AIDA 2156 EDA Summary\n")
    summary.append("## Data check\n")
    summary.append(f"- Observations: {len(df)} LGA-level records")
    summary.append(f"- Missing values in the analysis table: {int(df[measure_cols].isna().sum().sum())}")
    summary.append("- Urban-dominant definition: METRO or URBAN")
    summary.append(f"- Urban-dominant LGAs: {(df['Urban group'] == 'URBAN-DOMINANT').sum()}")
    summary.append(f"- Non-urban-dominant LGAs: {(df['Urban group'] == 'NON-URBAN-DOMINANT').sum()}\n")
    summary.append("## Main descriptive results\n")
    summary.append(
        f"- Green %: mean {df['Green %'].mean():.2f}, median {df['Green %'].median():.2f}, "
        f"range {df['Green %'].min():.2f} to {df['Green %'].max():.2f}."
    )
    for group, sub in df.groupby("Urban group"):
        summary.append(f"- {group}: n={len(sub)}, mean Green %={sub['Green %'].mean():.2f}.")
    summary.append("\n## Association results\n")
    summary.append("See `eda_correlation_regression_results.csv` for the complete results.")
    for _, row in corr.iterrows():
        summary.append(
            f"- {row['Outcome']}: Pearson r={row['Pearson r']:.3f}; "
            f"Spearman rho={row['Spearman rho']:.3f}; R-squared={row['R-squared']:.3f}."
        )
    summary.append("\n## Subgroup results\n")
    summary.append("Subgroup correlations are exploratory and are reported separately in `eda_subgroup_correlation_results.csv`.")
    for group in ["URBAN-DOMINANT", "NON-URBAN-DOMINANT"]:
        sub = subgroup[subgroup["Urban group"] == group]
        summary.append(f"- {group} (n={int(sub['N'].iloc[0])}):")
        for _, row in sub.iterrows():
            summary.append(
                f"  - {row['Outcome']}: Pearson r={row['Pearson r']:.3f}; "
                f"Spearman rho={row['Spearman rho']:.3f}."
            )
    summary.append("\n## Interpretation limits\n")
    summary.append("These are exploratory, area-level associations. They do not show that greenness causes differences in disease prevalence.")
    summary.append("The Green % measure includes natural and agricultural land, especially in large rural LGAs, and may not represent residents' access to usable green space.")
    summary.append("Urban and non-urban comparisons should be interpreted as exploratory because the groups are unequal in size and differ in many ways beyond greenness.")
    (OUT / "AIDA2156_EDA_summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")

    print(f"rows={len(df)}")
    print(f"missing={int(df[measure_cols].isna().sum().sum())}")
    print(corr.to_string(index=False))
    print(f"outputs={OUT}")


if __name__ == "__main__":
    main()
