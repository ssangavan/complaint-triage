from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

ROOT = Path(__file__).resolve().parents[1]
TEXT = "Consumer complaint narrative"
data = pd.read_csv(ROOT / "data" / "processed" / "complaints.csv",
                   parse_dates=["Date received"])
date = data["Date received"]
train = data[date < "2026-04-01"]
val = data[(date >= "2026-04-01") & (date < "2026-05-01")]

model = make_pipeline(
    TfidfVectorizer(ngram_range=(1, 2), min_df=5,
                    max_features=100_000, sublinear_tf=True),
    LogisticRegression(max_iter=1000, class_weight="balanced"),
)
print("Training...", flush=True)
model.fit(train[TEXT], train["Product"])

proba = model.predict_proba(val[TEXT])
res = pd.DataFrame({
    "actual": val["Product"].to_numpy(),
    "pred": model.classes_[proba.argmax(axis=1)],
    "conf": proba.max(axis=1),
})
res["correct"] = res["actual"] == res["pred"]

rows = []
for t in np.arange(0.20, 0.96, 0.01):
    routed = res[res["conf"] >= t]
    if len(routed):
        rows.append((round(t, 2), len(routed) / len(res), routed["correct"].mean()))
curve = pd.DataFrame(rows, columns=["threshold", "auto_routed", "accuracy"])
curve.to_csv(ROOT / "reports" / "threshold_curve.csv", index=False)

ok = curve[curve["accuracy"] >= 0.90]
if ok.empty:
    raise SystemExit("No threshold reaches 90% accuracy")
best = ok.iloc[0]
print("\nChosen:", best.round(3).to_dict())

routed = res[res["conf"] >= best["threshold"]]
print("\nAccuracy of auto-routed complaints, by predicted category:")
print(routed.groupby("pred")["correct"].agg(["count", "mean"]).round(3).to_string())
print("\nMost common mistakes (all April):")
print(res[~res["correct"]].value_counts(["actual", "pred"]).head(8).to_string())

(ROOT / "models").mkdir(exist_ok=True)
joblib.dump({"model": model, "threshold": float(best["threshold"])},
            ROOT / "models" / "triage.joblib")