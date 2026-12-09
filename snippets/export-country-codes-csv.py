# Export Global Country Codes to CSV with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import csv, requests

u = "https://restcountries.com/v3.1/all"
data = requests.get(u).json()
with open("countries.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(["Country", "Code"])
    for c in data:
        n = c["name"]["common"]
        w.writerow([n, c["cca2"]])
