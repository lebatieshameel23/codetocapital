# Extract Packing Slip Items into CSV with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import glob, re, csv

out = [["slip", "sku", "qty"]]
for p in glob.glob("slips/*.txt"):
    t = open(p).read()
    pat = r"([A-Z0-9]+)\s+(\d+)"
    for s, q in re.findall(pat, t):
        out.append([p, s, q])
f = open("inventory.csv", "w", newline="")
csv.writer(f).writerows(out)
