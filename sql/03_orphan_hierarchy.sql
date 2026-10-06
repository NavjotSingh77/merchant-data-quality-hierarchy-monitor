WITH parent_nodes AS (
  SELECT DISTINCT parent_id
  FROM merchant_master
  WHERE parent_id IS NOT NULL
)
SELECT m.*
FROM merchant_master m
LEFT JOIN parent_nodes p
  ON m.parent_id = p.parent_id
WHERE p.parent_id IS NULL;
