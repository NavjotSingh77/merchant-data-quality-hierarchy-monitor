WITH ranked AS (
  SELECT *,
         ROW_NUMBER() OVER (
           PARTITION BY merchant_name, parent_id, mcc_code
           ORDER BY merchant_id
         ) AS rn
  FROM merchant_master
)
SELECT *
FROM ranked
WHERE rn > 1;
