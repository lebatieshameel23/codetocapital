# Extract Billable Hours from PDF Timesheets in Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import glob, re
from pypdf import PdfReader
for f in glob.glob("timesheets/*.pdf"):
    t = ""
    for p in PdfReader(f).pages:
        t += p.extract_text() or ""
    m = re.search(r"Hours:\s*([\d.]+)", t)
    if m:
        print(f"{f}: {m.group(1)} hrs")
