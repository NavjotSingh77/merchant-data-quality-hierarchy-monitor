WITH checks AS (
  SELECT
    COUNT(*) AS total_rows,
    COUNTIF(mcc_code IS NULL OR mcc_code NOT IN
      ('5411','5812','5814','5912','5541','5311','5651','5732','7011','4722','7372','7399')) AS invalid_mcc_rows,
    COUNTIF(parent_id IS NULL OR parent_id NOT IN ('P001','P002','P003','P004')) AS orphan_parent_rows
  FROM merchant_master
)
SELECT *,
  SAFE_DIVIDE(invalid_mcc_rows,total_rows) AS invalid_mcc_rate,
  SAFE_DIVIDE(orphan_parent_rows,total_rows) AS orphan_parent_rate
FROM checks;
