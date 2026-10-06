# Splink configuration starter.
# The project intentionally keeps the matching configuration separate from
# deterministic validation so thresholds can be tuned with labelled examples.

def blocking_rules():
    return [
        "l.first_name = r.first_name",
        "l.parent_id = r.parent_id",
    ]

def comparison_fields():
    return ["merchant_name", "parent_id", "mcc_code", "channel"]
