# Create Client Billing Sheets in Excel with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import csv, openpyxl
wb = openpyxl.Workbook()
ws = wb.active
ws.append(["Client", "Hours", "Total"])
for c, h in csv.reader(open("raw.csv")):
    ws.append([c, float(h), float(h) * 85])
ws.column_dimensions["A"].width = 20
wb.save("billing.xlsx")
print("wrote billing.xlsx")
