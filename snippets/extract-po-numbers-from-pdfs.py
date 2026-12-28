# Find Purchase Order Numbers in Vendor PDFs with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import glob, re
from pypdf import PdfReader

for f in glob.glob("pos/*.pdf"):
  pdf = PdfReader(f)
  txt = pdf.pages[0].extract_text()
  m = re.search(r"PO\s*#?([A-Z0-9-]+)", txt)
  if m:
    print(f, m.group(1))
