from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
data = pd.read_csv(ROOT / "data" / "processed" / "complaints.csv",
                   parse_dates=["Date received"])

month = data["Date received"].dt.to_period("M").astype(str)
share = pd.crosstab(month, data["Product"], normalize="index") * 100

print(share.round(1).T.to_string())

reports = ROOT / "reports"
reports.mkdir(exist_ok=True)
share.plot(kind="bar", stacked=True, figsize=(12, 6), colormap="tab20")
plt.ylabel("Share of complaints with text (%)")
plt.xlabel("Month received")
plt.title("Product mix by month")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8)
plt.tight_layout()
plt.savefig(reports / "product_mix_by_month.png", dpi=150)