from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
HEALTH = ROOT / "figure-4.2.xlsx"
GREEN = ROOT / "lga_green_percentage_2023.csv"
OUTPUT = ROOT / "aida2156_eda_ready_2023.csv"


def main():
    health = pd.read_excel(HEALTH, sheet_name="Figure 4.2")
    health = health[health["LOCAL CODE"].astype(str).str.strip().ne("AB")].copy()
    health["LOCAL CODE"] = health["LOCAL CODE"].astype(str).str.strip()

    disease_wide = health.pivot_table(
        index=["LOCAL CODE", "LOCAL NAME", "Year"],
        columns="Disease",
        values="Age Standardized Prevalence Rate",
        aggfunc="first",
    ).reset_index()
    disease_wide.columns.name = None
    disease_wide = disease_wide.rename(
        columns={
            "LOCAL CODE": "LGA Code",
            "LOCAL NAME": "LGA Name (Health)",
            "Chronic Obstructive Pulmonary Disease (COPD)": "COPD %",
            "Diabetes": "Diabetes %",
            "Hypertension": "Hypertension %",
            "Ischemic Heart Disease": "IHD %",
        }
    )

    green = pd.read_csv(GREEN, encoding="utf-8-sig")
    green = green.rename(columns={"Green %": "Green %"})
    result = disease_wide.merge(
        green[["LGA Code", "LGA Name", "URBAN", "Green %"]],
        on="LGA Code",
        how="outer",
        validate="one_to_one",
        indicator=True,
    )
    if not (result["_merge"] == "both").all():
        raise ValueError(result.loc[result["_merge"] != "both", ["LGA Code", "_merge"]].to_string(index=False))
    result = result.drop(columns="_merge")
    result = result[
        [
            "LGA Code",
            "LGA Name",
            "URBAN",
            "Year",
            "Green %",
            "Diabetes %",
            "Hypertension %",
            "COPD %",
            "IHD %",
        ]
    ].sort_values("LGA Code")
    result.to_csv(OUTPUT, index=False, encoding="utf-8-sig")

    print(f"rows={len(result)}")
    print(f"columns={list(result.columns)}")
    print(f"missing_values={int(result.isna().sum().sum())}")
    print(f"output={OUTPUT}")


if __name__ == "__main__":
    main()
