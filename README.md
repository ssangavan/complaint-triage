# Complaint Triage with Human Fallback

## Question
Can incoming financial complaints be routed to the right product team
automatically, and which ones should go to a person instead?

## Data
CFPB Consumer Complaint Database narratives archive (historical, US).
Input: complaint narrative. Target: product category.

## Evaluation
- Train on older complaints, test on newer ones
- Macro-F1, so small categories count
- Share of complaints auto-routed at 90% accuracy on those routed
- Cost and speed per 1,000 complaints

## Compare
1. Majority-class baseline
2. TF-IDF + logistic regression
3. LLM classifier (not run; possible future work)

## Limitations
- Published narratives are not a representative sample of consumers
- Product labels may contain errors

## Data shift
Among complaints with text, credit reporting fell from 48% in December 2025
to 2% in January 2026. The cause has not been established.

![Product mix by month](reports/product_mix_by_month.png)

Training windows (Sep–Mar and Jan–Mar) are compared on April 2026.
May 2026 is held out for the final test.

## Validation results (April 2026)
TF-IDF + logistic regression, trained on Sep 2025 to Mar 2026.
Macro-F1: 0.729. Accuracy: 0.813.

| Review policy | Auto-routed | Accuracy when auto-routed |
|---|---|---|
| One threshold (0.57) | 74.2% | 90.0% |
| Per-category thresholds (chosen) | 70.2% | 92.1% |

Credit reporting, debt management, payday/personal loan and prepaid card
predictions always go to a person. Thresholds were tuned on April, so these
figures are likely optimistic.

## Test results (May 2026, 15,559 complaints)
- Macro-F1 0.728, accuracy 0.811
- 69.5% auto-routed, with 91.8% accuracy on those
- Auto-routed checking/savings predictions reached 89.7% precision,
  slightly below the 90% target
- Four categories are always sent to a person
- Results cover one test month of US data

## Run it
The data and model are not stored in this repo. Download the CFPB archive
exports (Sep 2025 to May 2026) into `data/`, then:

```
pip install -r requirements.txt
python src/prepare_data.py
python src/set_threshold.py
python src/category_thresholds.py
docker build -t complaint-triage .
docker run --rm -p 8000:8000 complaint-triage
```

Open http://127.0.0.1:8000/docs

## Status
- [x] Problem framing
- [x] Data collection
- [x] Cleaning and exploration
- [x] Modelling
- [x] Fallback threshold Analysis 
- [x] Cost Analysis
- [ ] API and Docker
- [ ] Final write-up
- [ ] Final write-up
