from pathlib import Path
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.pipeline import make_pipeline

ROOT = Path(__file__).resolve().parents[1]
TEXT = "Consumer complaint narrative"
data = pd.read_csv(ROOT / "data" / "processed" / "complaints.csv",
                   parse_dates=["Date received"])

date = data["Date received"]
val = data[(date >= "2026-04-01") & (date < "2026-05-01")]
windows = {"all_months": "2025-09-01", "recent_months": "2026-01-01"}

results = []
for window, start in windows.items():
    train = data[(date >= start) & (date < "2026-04-01")]
    models = {
        "majority": DummyClassifier(strategy="most_frequent"),
        "tfidf_logreg": make_pipeline(
            TfidfVectorizer(ngram_range=(1, 2), min_df=5,
                            max_features=100_000, sublinear_tf=True),
            LogisticRegression(max_iter=1000, class_weight="balanced"),
        ),
    }
    for name, model in models.items():
        model.fit(train[TEXT], train["Product"])
        pred = model.predict(val[TEXT])
        results.append({
            "window": window, "model": name, "train_rows": len(train),
            "macro_f1": f1_score(val["Product"], pred, average="macro"),
            "accuracy": accuracy_score(val["Product"], pred),
        })
        if name == "tfidf_logreg":
            print(f"\n=== {window} ===")
            print(classification_report(val["Product"], pred, digits=3))

table = pd.DataFrame(results).round(3)
print(table.to_string(index=False))
(ROOT / "reports").mkdir(exist_ok=True)
table.to_csv(ROOT / "reports" / "validation_results.csv", index=False)
