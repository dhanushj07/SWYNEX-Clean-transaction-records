# SWYNEX Task 01 - Clean Transaction Records

This is my submission for Task 1 of the SWYNEX Data Analyst Internship (Curriculum V2). The goal was to clean a synthetic retail sales dataset (`retail-sales-raw.csv`), log any bad or duplicate records, and verify the output with basic validation checks.

## Files in this repo
- `retail-sales-raw.csv` - Original unmodified input (525 rows, 8 columns).
- `retail-sales-clean-v2.csv` - Cleaned dataset with a calculated `revenue` column (483 rows, 9 columns).
- `quality-log.csv` - Log of removed duplicates and quarantined rows with reasons (42 rows).
- `validation.csv` - Three validation test cases (normal input, missing input, constraint violation).
- `clean_data.py` - Python script used to clean the data and create the output files.

## What I did
Using Python (`pandas`), I ran through the following steps:
1. Checked for exact duplicate rows across all columns and removed 25 duplicate `order_id` records (kept the first occurrence).
2. Parsed `date` strictly as `YYYY-MM-DD`. Any row with an invalid date or a missing `unit_price` was quarantined into `quality-log.csv` instead of being deleted or guessed.
   - 9 rows had only an invalid date
   - 7 rows had only a missing `unit_price`
   - 1 row had both issues
3. Trimmed extra spaces and fixed inconsistent casing in `category` (for example, `"home "` to `"Home"`).
4. Calculated `revenue = quantity * unit_price` for non-returned orders (`returned == 0`). Returned orders were set to `0.0`.

## Row reconciliation
- Raw input rows: **525**
- Exact duplicates removed: **25**
- Quarantined rows: **17**
- Clean rows kept: **483** (444 non-returned, 39 returned)
- Check: `483 + 25 + 17 = 525`
- Total non-returned revenue: **699,180.00**

## Validation summary
All three test cases in `validation.csv` passed:
- **T01 (Normal input):** Valid rows kept trimmed Title Case categories and correct `revenue` calculation.
- **T02 (Missing or empty input):** All rows with missing `unit_price` were moved to `quality-log.csv`; 0 missing prices remain in the clean file.
- **T03 (Constraint violation):** All 25 exact duplicate `order_id` rows and all invalid dates were caught and logged; 0 remain in the clean file.

## Assumptions & limitations
- All data is synthetic practice data provided by SWYNEX (no real customer records or credentials).
- Returned orders (`returned == 1`) stay in the clean file with `revenue = 0.0` so return counts are still easy to track.
- Missing prices and invalid dates were not imputed, to avoid skewing revenue or profitability numbers.

## How to run
If you want to reproduce the output locally, keep `retail-sales-raw.csv` and `clean_data.py` in the same folder and run:
```bash
python clean_data.py
