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

## Status
- [x] Problem framing
- [ ] Data collection
- [ ] Cleaning and exploration
- [ ] Modelling
- [ ] Fallback threshold and cost analysis
- [ ] API and Docker
- [ ] Final write-up
- [ ] Final write-up
