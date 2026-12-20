# Flatten Wide Spreadsheet Grids into CSV with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv("schedule.csv")
flat = df.melt(
    id_vars=["staff"],
    var_name="day",
    value_name="hours",
).dropna()
flat.to_csv("shifts.csv", index=False)
print(f"Saved {len(flat)} rows to CSV")
