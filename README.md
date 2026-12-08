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
3. LLM classifier (on a fixed sample)

## Limitations
- Published narratives are not a representative sample of consumers
- Product labels may contain errors

## Data shift
Among complaints with text, credit reporting fell from 48% in December 2025
to 2% in January 2026. The cause has not been established.

![Product mix by month](reports/product_mix_by_month.png)

Training windows (Sep–Mar and Jan–Mar) are compared on April 2026.
May 2026 is held out for the final test.

## Status
- [x] Problem framing
- [x] Data collection
- [ ] Cleaning and exploration
- [ ] Modelling
- [ ] Fallback threshold and cost analysis
- [ ] API and Docker
- [ ] Final write-up
- [ ] Final write-up
