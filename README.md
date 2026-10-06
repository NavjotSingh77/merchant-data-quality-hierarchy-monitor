# Merchant Data Quality & Hierarchy Monitor

A portfolio implementation of a merchant master-data quality monitoring workflow using Python, SQL, hierarchy validation, entity-resolution concepts and Excel reporting.

## Business problem
Merchant reference data can contain invalid industry codes, broken parent/child links, duplicates and missing values. These defects can affect account maintenance, reporting and downstream analytics.

## Pipeline
Raw merchant data → profiling → rule validation → hierarchy checks → duplicate/entity-resolution candidates → SQL quality metrics → Excel dashboard

## Included checks
- Invalid MCC codes
- Orphaned parent hierarchy links
- Duplicate merchant candidates
- Missing values
- Rule-level error rates

## SQL
The `sql/` directory demonstrates:
- CTEs
- `ROW_NUMBER()`
- self/left joins
- conditional aggregation
- `SAFE_DIVIDE`
- quality-rate calculations suitable for BigQuery

## Generate and validate
```bash
python python/generate_data.py
python python/profile_quality.py
python run_quality.py
```

## BigQuery
Create a BigQuery sandbox dataset and upload `data/raw/merchant_master.csv` as `merchant_master`. Then run the SQL files in order.

## Excel
Use `excel/dashboard_instructions.md` to build the dashboard with Power Query, PivotTables, XLOOKUP and conditional formatting.

## Entity resolution
The `splink/` directory provides the starting matching configuration. For a production implementation, tune comparison weights and thresholds against labelled duplicate/non-duplicate pairs.

## Data
All included merchant records are synthetic and intentionally contain controlled data-quality defects. No confidential or proprietary merchant data is included.

## Portfolio relevance
Demonstrates SQL, Python/Pandas, BigQuery-style analytics, data profiling, validation, hierarchy integrity, entity resolution, Excel reporting and data-quality governance.
