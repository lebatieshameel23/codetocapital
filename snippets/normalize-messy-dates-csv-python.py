# Normalize Messy Date Columns in CSV with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv("messy_sales.csv")
df["date"] = pd.to_datetime(
    df["date"], format="mixed"
).dt.strftime("%Y-%m-%d")
df.to_csv("clean_sales.csv", index=False)
print(f"Cleaned {len(df)} date rows")
