# Original-to-output workflow

`retail-sales-raw.csv` (original, unchanged)
        |
        v
Load CSV and inspect schema / nulls / duplicate keys
        |
        v
Trim text fields and normalize category labels
        |
        v
Remove exact duplicate order_id rows (keep first)
        |
        v
Validate dates and unit_price
        |                         |
        | valid                    | invalid date or missing price
        v                         v
retail-sales-clean.csv     rejected_records_for_review.csv
        |
        v
Run validation checks and write quality_log.csv / validation_evidence.csv

The rejected-records file is an audit trail; no missing price or invalid date is silently fabricated.
