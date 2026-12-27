# Export Latest FDA Food Recalls to CSV in Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd, requests
api = "https://api.fda.gov/food/"
url = api + "enforcement.json?limit=25"
raw = requests.get(url).json()["results"]
cols = ["recalling_firm", "status"]
df = pd.DataFrame(raw)[cols]
df.to_csv("recalls.csv", index=False)
print(f"Saved {len(df)} food recalls")
