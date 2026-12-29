# Match Card Charges Against Expense Receipts in Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd
card = pd.read_csv("card_charges.csv")
claims = pd.read_csv("claims.csv")
m = card.merge(claims, on="ref", how="left")
missing = m[m["claim_id"].isna()]
missing.to_csv("unmatched.csv", index=False)
print(f"Flagged {len(missing)} missing")
