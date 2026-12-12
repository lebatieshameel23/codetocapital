# Create Filterable Excel Tables with 9 Lines of Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd
from openpyxl.worksheet.table import Table
df = pd.read_csv("sales.csv")
with pd.ExcelWriter("out.xlsx") as wr:
    df.to_excel(wr, index=False)
    ws = wr.sheets["Sheet1"]
    ref = ws.dimensions
    tab = Table(displayName="Data", ref=ref)
    ws.add_table(tab)
