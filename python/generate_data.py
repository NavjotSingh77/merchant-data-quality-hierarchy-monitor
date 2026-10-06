from pathlib import Path
import random
import pandas as pd

random.seed(42)
out = Path("data/raw/merchant_master.csv")
out.parent.mkdir(parents=True, exist_ok=True)

parents = [("P001","Global Retail"),("P002","Global Food"),("P003","Global Travel"),("P004","Global Technology")]
valid_codes = ["5411","5812","5814","5912","5541","5311","5651","5732","7011","4722","7372","7399"]

rows=[]
for i in range(1,101):
    pid, pname = random.choice(parents)
    code = random.choice(valid_codes)
    if i in [7,18,44,71]: code = "BAD" + str(i)
    if i in [12,39,63]: pid = "P999"
    rows.append([f"M{i:04d}",f"Merchant {i}",pid,pname,code,random.choice(["ONLINE","STORE","MOBILE"])])
df=pd.DataFrame(rows,columns=["merchant_id","merchant_name","parent_id","parent_name","mcc_code","channel"])
df.to_csv(out,index=False)
print(f"Wrote {len(df)} rows to {out}")
