# Excel Dashboard

Load the outputs from `data/processed/` into Excel and create:

## KPI cards
- Total merchant records
- Invalid MCC count/rate
- Orphan hierarchy count/rate
- Duplicate candidate count

## Recommended sheets
1. `Executive Dashboard`
2. `Rule Summary`
3. `Invalid Codes`
4. `Orphan Hierarchy`
5. `Duplicates`
6. `Raw Data`

## Excel features
- Power Query for importing/refreshing CSV outputs
- PivotTables for rule-level counts
- XLOOKUP for code/parent reference enrichment
- Conditional formatting for failed rules
- Slicers for channel/parent/category

The dashboard should make it immediately visible which validation rule contributes most to the overall data-quality error rate.
