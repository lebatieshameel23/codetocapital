# Catch Unbilled Client Hours Across CSVs with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

log = pd.read_csv("hours.csv")
inv = pd.read_csv("billed.csv")
df = pd.merge(log, inv, on="project")
df["leak"] = df["logged"] - df["billed"]
lost = df[df["leak"] > 0]
lost.to_csv("unbilled.csv", index=False)
print(f"Found {len(lost)} leaks")
