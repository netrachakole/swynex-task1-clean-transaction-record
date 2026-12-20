#!/usr/bin/env python3
"""
Swynex Technology - Data Analyst Internship, Task 1
Clean transaction records from retail-sales-raw.csv.

Run:
    python run_cleaning.py

Requirements:
    Python 3.9+
    pandas
Place retail-sales-raw.csv in the same folder as this script.
"""
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
INPUT = HERE / "retail-sales-raw.csv"
OUT = HERE

df = pd.read_csv(INPUT, dtype={"order_id": "string", "date": "string"})
df.insert(0, "source_row", range(2, len(df) + 2))

for col in ["order_id", "region", "category"]:
    df[col] = df[col].astype("string").str.strip()
df["category"] = df["category"].str.title()
df["date_parsed"] = pd.to_datetime(df["date"], errors="coerce")

duplicate_mask = df.duplicated(subset=["order_id"], keep="first")
duplicates_removed = int(duplicate_mask.sum())
deduped = df.loc[~duplicate_mask].copy()

invalid_date = deduped["date_parsed"].isna()
missing_price = deduped["unit_price"].isna()
reject_mask = invalid_date | missing_price

rejected = deduped.loc[reject_mask].copy()
def reason(row):
    issues = []
    if pd.isna(row["date_parsed"]):
        issues.append("invalid_date")
    if pd.isna(row["unit_price"]):
        issues.append("missing_unit_price")
    return ";".join(issues)

rejected["rejection_reason"] = rejected.apply(reason, axis=1)
rejected["date"] = rejected["date_parsed"].dt.strftime("%Y-%m-%d")
rejected[["source_row","order_id","date","region","category","quantity",
          "unit_price","unit_cost","returned","rejection_reason"]].to_csv(
    OUT / "rejected_records_for_review.csv", index=False
)

clean = deduped.loc[~reject_mask].copy()
clean["date"] = clean["date_parsed"].dt.strftime("%Y-%m-%d")
clean = clean[["order_id","date","region","category","quantity",
               "unit_price","unit_cost","returned"]].sort_values("order_id")
clean.to_csv(OUT / "retail-sales-clean.csv", index=False)

quality = pd.DataFrame([
    ["Input rows", len(df), "Loaded from retail-sales-raw.csv", "Source retained"],
    ["Duplicate order IDs", duplicates_removed, "Extra duplicate rows removed; first occurrence retained", "Deduplicated by order_id"],
    ["Invalid dates", int(invalid_date.sum()), "Unparseable dates after deduplication", "Excluded and listed for review"],
    ["Missing unit prices", int(missing_price.sum()), "Blank unit_price values after deduplication", "Excluded; not imputed"],
    ["Rejected unique records", len(rejected), "Union of invalid-date and missing-price records", "See rejected_records_for_review.csv"],
    ["Final clean rows", len(clean), "Rows passing all required checks", "See retail-sales-clean.csv"],
], columns=["check","records_affected","finding","action_taken"])
quality.to_csv(OUT / "quality_log.csv", index=False)

checks = [
    ["T01","Unique order IDs","All order_id values unique",
     f"{clean['order_id'].duplicated().sum()} duplicates",
     "PASS" if clean["order_id"].is_unique else "FAIL",
     "retail-sales-clean.csv"],
    ["T02","Valid dates","All dates parse as YYYY-MM-DD",
     f"{pd.to_datetime(clean['date'], errors='coerce').isna().sum()} invalid dates",
     "PASS" if pd.to_datetime(clean["date"], errors="coerce").notna().all() else "FAIL",
     "retail-sales-clean.csv"],
    ["T03","Missing prices","No missing unit_price values",
     f"{clean['unit_price'].isna().sum()} missing values",
     "PASS" if clean["unit_price"].notna().all() else "FAIL",
     "retail-sales-clean.csv"],
]
pd.DataFrame(checks, columns=["test_id","test_case","expected","observed","pass_fail","evidence"]).to_csv(
    OUT / "validation_evidence.csv", index=False
)
print(f"Complete: {len(clean)} clean rows; {len(rejected)} rejected; {duplicates_removed} duplicate rows removed.")
