# Automate Weekly Excel Report Merges with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import glob, pandas as pd

files = glob.glob("daily_*.csv")
dfs = [pd.read_csv(f) for f in files]
df = pd.concat(dfs, ignore_index=True)
summary = df.groupby("item")["total"].sum()
summary.to_csv("weekly_summary.csv")
print(f"Merged {len(files)} daily files.")
