# Reconcile Bank Payouts Against Orders with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

orders = pd.read_csv("orders.csv")
bank = pd.read_csv("payouts.csv")
m = orders.merge(bank, on="order_id")
m["diff"] = m["expected"] - m["paid"]
flagged = m[m["diff"] != 0]
flagged.to_csv("flags.csv", index=False)
print(f"Flagged {len(flagged)} mismatches")
