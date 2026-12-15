# Catch Unearned Early-Pay Discounts with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv(
    "bills.csv", parse_dates=["inv", "paid"]
)
days = (df["paid"] - df["inv"]).dt.days
leaks = df[(days > 10) & (df["disc"] > 0)]
print(leaks[["client", "disc"]])
