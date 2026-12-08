# Complaint Triage with Human Fallback

Routes financial complaints to a product category from their text, and sends
uncertain cases to a person.

**May 2026 test (15,559 complaints):** 69.5% auto-routed with 91.8% accuracy.

## Data
CFPB Consumer Complaint Database narratives archive (US),
September 2025 to May 2026: 242,647 complaints with text after removing
duplicates. See the [data dictionary](docs/data_dictionary.md).

## Data shift
Among complaints with text, credit reporting fell from 48% in December 2025
to 2% in January 2026. The cause has not been established.

![Product mix by month](reports/product_mix_by_month.png)

## Method
- TF-IDF + logistic regression, compared with a majority-class baseline
- Train: Sep 2025 to Mar 2026. Validation: April. Test: May
- All-months training (macro-F1 0.729) slightly beat Jan to Mar only (0.723)
- Per-category confidence thresholds, targeting 90% accuracy

## Results
| | April (validation) | May (test) |
|---|---|---|
| Macro-F1 | 0.729 | 0.728 |
| Accuracy, all complaints | 0.813 | 0.811 |
| Auto-routed | 70.2% | 69.5% |
| Accuracy when auto-routed | 92.1% | 91.8% |

Credit reporting, debt management, payday/personal loan and prepaid card
predictions always go to a person.

## Run it
Download the archive exports (Sep 2025 to May 2026) into `data/`, then:

```
pip install -r requirements.txt
python src/prepare_data.py
python src/set_threshold.py
python src/category_thresholds.py
docker build -t complaint-triage .
docker run --rm -p 8000:8000 complaint-triage
```

Open http://127.0.0.1:8000/docs

## Limitations
- Published narratives are not a representative sample of consumers
- Product labels may contain errors
- Only exact duplicates were removed; near-identical letters may remain
- One test month; auto-routed checking/savings precision was 89.7%,
  just under target
- No cost analysis or LLM comparison yet