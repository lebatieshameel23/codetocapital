# Highlight Overdue Balances in Excel with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import csv, openpyxl as ox
from openpyxl.styles import Font
wb = ox.Workbook()
ws, red = wb.active, Font(color="FF0000")
for r in csv.reader(open("raw.csv")):
    ws.append(r)
    if r[2].isdigit() and int(r[2]) > 30:
        ws.cell(ws.max_row, 3).font = red
wb.save("overdue.xlsx")
print("wrote overdue.xlsx")
