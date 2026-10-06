import pandas as pd
from pathlib import Path
from python.validation import run_checks

out = Path("data/processed")
out.mkdir(parents=True, exist_ok=True)

checks = run_checks()
summary=[]
for name, data in checks.items():
    data.to_csv(out / f"{name}.csv", index=False)
    summary.append({"rule":name,"failed_rows":len(data)})

pd.DataFrame(summary).to_csv(out/"quality_summary.csv", index=False)
print(pd.DataFrame(summary))
