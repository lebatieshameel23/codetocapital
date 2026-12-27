# Find Conflicting Vendor Tax IDs with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv("vendors.csv")
grp = df.groupby("ein")["name"]
bad = df[grp.transform("nunique") > 1]
bad = bad.sort_values("ein")
bad[["ein", "name"]].to_csv(
    "dupes.csv", index=False
)
print(f"Flagged {len(bad)} conflicts")
