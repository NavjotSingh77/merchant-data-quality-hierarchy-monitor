# Example Great Expectations-style checks.
# Install great_expectations and adapt these expectations to your GE version.

EXPECTATIONS = {
    "merchant_id_not_null": "merchant_id must not be null",
    "merchant_name_not_null": "merchant_name must not be null",
    "mcc_code_not_null": "mcc_code must not be null",
    "parent_id_not_null": "parent_id must not be null",
    "mcc_code_format": "mcc_code should contain four numeric characters",
}
