# Export US Inflation History to CSV with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import csv, requests

u = "http://api.worldbank.org/v2/country/US"
u += "/indicator/FP.CPI.TOTL.ZG?format=json"
raw = requests.get(u, timeout=10).json()[1]
with open("cpi.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "cpi_pct"])
    for r in raw:
        w.writerow([r["date"], r["value"]])
