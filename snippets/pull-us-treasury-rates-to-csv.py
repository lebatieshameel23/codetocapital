# Pull Live US Treasury Rates to CSV with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import csv, requests
u = ("https://api.fiscaldata.treasury.gov"
     "/services/api/fiscal_service/v2/"
     "accounting/od/avg_interest_rates")
rows = requests.get(u).json()["data"]
with open("rates.csv","w",newline="") as f:
    w = csv.DictWriter(f, rows[0].keys())
    w.writeheader()
    w.writerows(rows)
