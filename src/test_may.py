from pathlib import Path
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, f1_score

ROOT = Path(__file__).resolve().parents[1]
TEXT = "Consumer complaint narrative"
data = pd.read_csv(ROOT / "data" / "processed" / "complaints.csv",
                   parse_dates=["Date received"])
date = data["Date received"]
test = data[(date >= "2026-05-01") & (date < "2026-06-01")]

bundle = joblib.load(ROOT / "models" / "triage.joblib")
model = bundle["model"]
proba = model.predict_proba(test[TEXT])
pred = model.classes_[proba.argmax(axis=1)]
limit = pd.Series(pred).map(bundle["category_thresholds"]).to_numpy()
auto = proba.max(axis=1) >= limit
actual = test["Product"].to_numpy()

report = "\n".join([
    f"Test rows: {len(test):,}",
    f"Macro-F1: {f1_score(actual, pred, average='macro'):.3f}",
    f"Accuracy: {accuracy_score(actual, pred):.3f}",
    f"Auto-routed: {auto.mean():.1%}",
    f"Accuracy when auto-routed: {(actual[auto] == pred[auto]).mean():.1%}",
    "",
    "Auto-routed only, by category:",
    classification_report(actual[auto], pred[auto], digits=3, zero_division=0),
])
print(report)
(ROOT / "reports" / "may_test.txt").write_text(report, encoding="utf-8")