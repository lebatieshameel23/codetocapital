# Split Raw CSVs into Multi-Tab Excel with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd
from openpyxl.styles import Font
df = pd.read_csv("sales.csv")
with pd.ExcelWriter("report.xlsx") as w:
    for cat, sub in df.groupby("Dept"):
        sub.to_excel(w, cat, index=False)
        ws = w.sheets[cat]
        for c in ws[1]:
            c.font = Font(bold=True)
print("Created multi-tab report")
