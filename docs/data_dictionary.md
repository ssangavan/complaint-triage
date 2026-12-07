# Data Dictionary

Source: CFPB Consumer Complaint Database narratives archive

| Column | Meaning | Use |
|---|---|---|
| Complaint ID | Unique complaint number | Remove duplicate records |
| Date received | Date the CFPB received it | Time-based split |
| Product | Product category | Target |
| Consumer complaint narrative | Consumer's own description | Model input |

## Notes
- About 97% of rows in the May 2026 export have no narrative
- Other columns are excluded: the model uses only the complaint text
- Exact duplicate narratives (ignoring case and spacing) are removed