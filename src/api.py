from pathlib import Path
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
bundle = joblib.load(ROOT / "models" / "triage.joblib")
model = bundle["model"]
thresholds = bundle["category_thresholds"]

app = FastAPI(title="Complaint Triage")


class Complaint(BaseModel):
    text: str = Field(min_length=20)


@app.post("/triage")
def triage(complaint: Complaint):
    proba = model.predict_proba([complaint.text])[0]
    best = proba.argmax()
    category = str(model.classes_[best])
    confidence = float(proba[best])
    auto = confidence >= thresholds[category]
    return {
        "decision": "auto_route" if auto else "human_review",
        "suggested_category": category,
        "confidence": round(confidence, 3),
    }