from pathlib import Path
import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TEXT = "Consumer complaint narrative"
data = pd.read_csv(ROOT / "data" / "processed" / "complaints.csv",
                   parse_dates=["Date received"])
date = data["Date received"]
val = data[(date >= "2026-04-01") & (date < "2026-05-01")]

bundle = joblib.load(ROOT / "models" / "triage.joblib")
model = bundle["model"]
proba = model.predict_proba(val[TEXT])
res = pd.DataFrame({
    "actual": val["Product"].to_numpy(),
    "pred": model.classes_[proba.argmax(axis=1)],
    "conf": proba.max(axis=1),
})
res["correct"] = res["actual"] == res["pred"]

thresholds = {}
for cat in model.classes_:
    sub = res[res["pred"] == cat]
    thresholds[cat] = 1.01  # 1.01 means always send to a person
    for t in np.arange(0.20, 0.995, 0.01):
        routed = sub[sub["conf"] >= t]
        if len(routed) >= 50 and routed["correct"].mean() >= 0.90:
            thresholds[cat] = round(float(t), 2)
            break

res["auto"] = res["conf"] >= res["pred"].map(thresholds)
auto = res[res["auto"]]

table = pd.DataFrame({
    "threshold": pd.Series(thresholds),
    "auto_count": auto["pred"].value_counts(),
    "accuracy": auto.groupby("pred")["correct"].mean(),
}).fillna({"auto_count": 0})
print(table.round(3).to_string())
print(f"\nAuto-routed: {res['auto'].mean():.1%}")
print(f"Accuracy of auto-routed: {auto['correct'].mean():.1%}")

table.round(3).to_csv(ROOT / "reports" / "category_thresholds.csv")
bundle["category_thresholds"] = thresholds
joblib.dump(bundle, ROOT / "models" / "triage.joblib")