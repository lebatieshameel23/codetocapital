# Extract Bank Statement Balances with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
from pathlib import Path
import re, pypdf

pat = re.compile(r"Balance:\s*\$([\d,.]+)")
for f in Path(".").glob("*.pdf"):
    t = pypdf.PdfReader(f).pages[0]
    txt = t.extract_text() or ""
    m = pat.search(txt)
    if m:
        print(f"{f.name}: ${m.group(1)}")
