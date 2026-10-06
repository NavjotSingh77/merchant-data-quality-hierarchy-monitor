import pandas as pd

VALID_MCC = {"5411","5812","5814","5912","5541","5311","5651","5732","7011","4722","7372","7399"}
VALID_PARENTS = {"P001","P002","P003","P004"}

def run_checks(path="data/raw/merchant_master.csv"):
    df = pd.read_csv(path, dtype=str).fillna("")
    checks = {}
    checks["invalid_mcc"] = df.loc[~df.mcc_code.isin(VALID_MCC)].copy()
    checks["orphan_parent"] = df.loc[~df.parent_id.isin(VALID_PARENTS)].copy()
    checks["duplicate_names"] = df[df.duplicated("merchant_name", keep=False)].copy()
    checks["missing_values"] = df[df.isna().any(axis=1)].copy()
    return checks

if __name__ == "__main__":
    checks = run_checks()
    for name, rows in checks.items():
        print(f"{name}: {len(rows)}")
