# Find Unbilled Shipped Orders Fast with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd
df = pd.read_csv("orders.csv")
bad = df[
    (df["status"] == "Delivered")
    & df["invoice_id"].isna()
]
val = bad["total"].sum()
print(f"Unbilled: {len(bad)} (${val:,.0f})")
bad.to_csv("unbilled.csv", index=False)
