import pandas as pd

df = pd.read_csv("data/raw/merchant_master.csv", dtype=str)
profile = pd.DataFrame({
    "column": df.columns,
    "dtype": [str(x) for x in df.dtypes],
    "nulls": [int(df[c].isna().sum()) for c in df.columns],
    "unique_values": [int(df[c].nunique()) for c in df.columns],
})
profile.to_csv("data/processed/profile.csv", index=False)
print(profile)
