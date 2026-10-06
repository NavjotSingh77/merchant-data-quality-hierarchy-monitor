SELECT *
FROM merchant_master
WHERE mcc_code IS NULL
   OR mcc_code NOT IN ('5411','5812','5814','5912','5541','5311',
                       '5651','5732','7011','4722','7372','7399');
