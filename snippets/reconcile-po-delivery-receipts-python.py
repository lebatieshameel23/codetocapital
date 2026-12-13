# Reconcile Purchase Orders Against Delivery Receipts in Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

po = pd.read_csv("po.csv")
rc = pd.read_csv("received.csv")
m = po.merge(rc, on="sku", how="left")
m["received"] = m["received"].fillna(0)
short = m[m["ordered"] > m["received"]]
short.to_csv("shortages.csv", index=False)
print(f"Flagged {len(short)} shortages")
