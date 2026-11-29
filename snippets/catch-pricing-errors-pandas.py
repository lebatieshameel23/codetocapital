# Catch Below-Cost Pricing Errors with 8 Lines of Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv("orders.csv")
err = df[df["price"] < df["cost"]]
cols = ["id", "price", "cost"]
flagged = err[cols]
flagged.to_csv("errors.csv", index=False)
print(f"Found {len(flagged)} errors")
