# Prepend Dates to Filenames with 10 Lines of Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
from datetime import date
from pathlib import Path

for f in Path("scans").iterdir():
    if f.is_file():
        t = f.stat().st_mtime
        d = date.fromtimestamp(t)
        out = f.with_name(f"{d}_{f.name}")
        f.rename(out)
        print(f"dated: {out.name}")
