# Spot Inconsistent Item Pricing with 8 Lines of Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv("orders.csv")
bad = df.groupby("sku").filter(
    lambda g: g["price"].nunique() > 1
)
cols = ["sku", "vendor", "price"]
print(bad[cols].sort_values("sku"))
