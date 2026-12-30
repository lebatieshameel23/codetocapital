# Track Disk Usage on a Schedule with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
from datetime import date
import shutil

total, used, free = shutil.disk_usage(".")
pct = round((used / total) * 100, 1)
log = f"{date.today()}: {pct}% used\n"
with open("disk_log.txt", "a") as f:
    f.write(log)
print(f"Logged: {pct}% disk used")
