# Turn Raw Expense CSVs into Formatted Excel with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import csv, openpyxl as ox
wb = ox.Workbook(); ws = wb.active
with open("costs.csv") as f:
    r = csv.reader(f); ws.append(next(r))
    for item, cost in r:
        ws.append([item, float(cost)])
ws.freeze_panes = "A2"
for c in ws["B"][1:]:
    c.number_format = "$#,##0.00"
wb.save("report.xlsx")
