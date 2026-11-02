"""Release checks for the executed AIDA 2154 image workflow."""
from pathlib import Path
import pandas as pd

COURSE = Path(__file__).resolve().parents[1]
OUT = COURSE / "outputs"
df = pd.read_csv(OUT / "lga_green_image_validation.csv")
metrics = pd.read_csv(OUT / "image_validation_metrics.csv")
assert len(df) == 132
assert df["LGA Code"].is_unique
assert df[["GGC Green %", "Existing Green %", "Index mean", "Index median"]].notna().all().all()
assert len(metrics) == 2
assert (OUT / "representative_failure_cases.csv").exists()
print("AIDA 2154 assertions passed")
