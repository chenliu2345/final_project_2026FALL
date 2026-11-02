"""Release checks for AIDA 2156."""
from pathlib import Path
import pandas as pd

COURSE = Path(__file__).resolve().parent.parent
DATA = COURSE / "data" / "aida2156_eda_ready_2023.csv"
OUT = COURSE / "output"
df = pd.read_csv(DATA)
assert len(df) == 132
assert df["LGA Code"].is_unique
assert df["Year"].eq(2023).all()
fields = ["Green %", "Diabetes %", "Hypertension %", "COPD %", "IHD %"]
assert df[fields].notna().all().all()
assert df[fields].apply(lambda col: col.between(0, 100).all()).all()
for required in ["eda_correlation_regression_results.csv", "sensitivity-results.csv", "spatial-dependence-diagnostics.csv", "claim-evidence-index.csv"]:
    assert (OUT / required).exists(), required
print("AIDA 2156 assertions passed")
