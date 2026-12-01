# Flag Overdue Invoices in CSV with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv("invoices.csv")
df["due"] = pd.to_datetime(df["due"])
today = pd.Timestamp.today()
unpaid = df[df["status"] != "PAID"]
overdue = unpaid[unpaid["due"] < today]
overdue.to_csv("past_due.csv", index=False)
print(f"Saved {len(overdue)} overdue rows")
