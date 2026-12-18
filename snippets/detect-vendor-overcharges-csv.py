# Detect Vendor Overcharges Across Two CSVs in Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd
inv = pd.read_csv("invoices.csv")
rates = pd.read_csv("contracts.csv")
m = inv.merge(rates, on="sku")
m["diff"] = m["billed"] - m["contract"]
over = m[m["diff"] > 0]
over.to_csv("audit.csv", index=False)
print(f"Flagged {len(over)} overcharges")
