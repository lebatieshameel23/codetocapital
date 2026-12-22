# Classify Return Reasons Fast with 9 Lines of Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import requests
url = "http://localhost:11434/api/generate"
cases = ["Crushed box", "Too tight"]
for txt in cases:
    p = f"Pick DAMAGE or FIT: {txt}"
    data = {"model": "llama3.2",
            "prompt": p, "stream": False}
    r = requests.post(url, json=data)
    print(f"{txt}: {r.json()['response']}")
