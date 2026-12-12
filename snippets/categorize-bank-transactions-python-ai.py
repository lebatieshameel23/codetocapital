# Categorize Bank Transactions with Python and Local AI
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import requests
url = "http://localhost:11434/api/generate"
for tx in ["UBER", "AWS BILL", "STAPLES"]:
    p = f"Pick 1 word category for: {tx}"
    body = {"model": "llama3.2",
            "prompt": p, "stream": False}
    res = requests.post(url, json=body)
    cat = res.json()["response"].strip()
    print(f"{tx} -> {cat}")
