# Add Live SUM Formulas to Excel Exports with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import pandas as pd

df = pd.read_csv("expenses.csv")
with pd.ExcelWriter("report.xlsx") as w:
    df.to_excel(w, index=False)
    ws = w.sheets["Sheet1"]
    r = len(df) + 2
    ws[f"A{r}"] = "Total"
    ws[f"B{r}"] = f"=SUM(B2:B{r-1})"
    ws[f"B{r}"].number_format = "$#,##0"
