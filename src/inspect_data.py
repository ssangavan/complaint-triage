from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

files = sorted(DATA_DIR.glob("*.csv"))
if not files:
    raise SystemExit(f"No CSV found in {DATA_DIR}")

path = files[0]
df = pd.read_csv(path, low_memory=False)

print("File:", path.name)
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nShare missing:")
print(df.isna().mean().round(2))

for col in df.columns:
    if col.strip().lower() == "product":
        print("\nProduct counts:")
        print(df[col].value_counts())