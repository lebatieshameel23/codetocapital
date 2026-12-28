# Sum Weekly Timesheet Hours by Client with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv("timesheets.csv")
bill = df[df["billable"] == 1]
res = bill.groupby("client")["hours"].sum()
res.to_csv("billed_hours.csv")
print(f"Exported {len(res)} client totals")
