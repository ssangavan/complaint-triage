from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
OUT_DIR = DATA_DIR / "processed"
TEXT = "Consumer complaint narrative"
COLS = ["Complaint ID", "Date received", "Product", TEXT]

parts = []
for path in sorted(DATA_DIR.glob("*.csv")):
    df = pd.read_csv(path, usecols=COLS, low_memory=False)
    kept = df.dropna(subset=[TEXT])
    print(f"{path.name}: {len(df):,} rows, {len(kept):,} with text")
    parts.append(kept)

data = pd.concat(parts, ignore_index=True)
data["Date received"] = pd.to_datetime(data["Date received"])
data = data.sort_values("Date received").drop_duplicates("Complaint ID")

# Remove repeated template letters so they can't appear in both train and test
key = data[TEXT].str.lower().str.split().str.join(" ")
before = len(data)
data = data[~key.duplicated()]
print(f"\nDuplicate texts removed: {before - len(data):,}")

print("\nRows by month:")
print(data["Date received"].dt.to_period("M").value_counts().sort_index())
print("\nRows by product:")
print(data["Product"].value_counts())

OUT_DIR.mkdir(exist_ok=True)
data.to_csv(OUT_DIR / "complaints.csv", index=False)