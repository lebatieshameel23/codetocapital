# Fix Blank Exported Spreadsheet Cells with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv("raw_export.csv")
df["account"] = df["account"].ffill()
df = df.dropna(subset=["amount"])
df.to_csv("clean_export.csv", index=False)
print(f"Saved {len(df)} clean rows")
