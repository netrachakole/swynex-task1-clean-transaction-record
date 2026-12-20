# Swynex Technology — Data Analyst Internship
## Task 1: Clean Transaction Records

### Project summary
This is a simulated retail profitability data-cleaning exercise using the supplied fictional practice dataset `retail-sales-raw.csv`.

### Input files
- `retail-sales-raw.csv` — original practice input (525 rows, 8 columns).
- `validation-template.csv` — supplied three-case validation template.

### Cleaning workflow
1. Load the supplied CSV and preserve the original source file unchanged.
2. Trim whitespace from text fields and standardize category capitalization.
3. Inspect duplicate `order_id` values. The repeated IDs in this dataset are exact duplicate rows; retain the first occurrence and remove the extra copies.
4. Parse `date` values. Unparseable dates are not guessed or repaired.
5. Inspect `unit_price`. Missing prices are not inferred from `unit_cost` or other rows.
6. Exclude records with invalid dates and/or missing unit prices from the analysis-ready clean CSV. Keep them in `rejected_records_for_review.csv` with a reason.
7. Validate the output for unique order IDs, valid dates, and non-missing prices.

### Results
- Original rows: 525
- Duplicate extra rows removed: 25
- Rows after deduplication: 500
- Unique records with invalid dates: 10
- Unique records with missing unit prices: 8
- Unique records quarantined (overlap counted once): 17
- Final clean rows: 483

### Deliverables
- `retail-sales-clean.csv` — analysis-ready output.
- `quality_log.csv` — issue counts, findings and actions.
- `validation_evidence.csv` — three validation cases with expected result, observed result, pass/fail and evidence.
- `validation-template-completed.csv` — supplied template completed.
- `rejected_records_for_review.csv` — excluded records and rejection reasons for audit.
- `run_cleaning.py` — reproducible cleaning script.
- `retail-sales-raw.csv` and `validation-template.csv` — original supplied inputs.

### Reproduce the workflow
Requirements: Python 3.9+ and pandas.

1. Keep the two supplied input CSV files in this folder.
2. Install pandas if needed: `python -m pip install pandas`
3. Run: `python run_cleaning.py`

The script regenerates the clean CSV, quality log, validation evidence, and rejected-records file.

### Assumptions and limitations
- `order_id` is treated as the unique transaction key.
- Duplicate order IDs are removed by keeping the first occurrence. In this dataset, repeated rows were exact copies.
- Dates that cannot be parsed are treated as invalid; no date is inferred.
- Missing `unit_price` values are not imputed because no authoritative source price is provided.
- Records with invalid dates or missing prices are excluded from the analysis-ready output but retained in a separate review file.
- This is a fictional practice dataset. No real customer, client, production system, or account data was accessed.
