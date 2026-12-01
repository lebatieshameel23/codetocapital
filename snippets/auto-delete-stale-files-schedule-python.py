# Auto-Delete Stale Files on a Schedule with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
from pathlib import Path
import time

cutoff = time.time() - (30 * 86400)
for file in Path("exports").glob("*.csv"):
    if file.stat().st_mtime < cutoff:
        file.unlink()
        print(f"Removed: {file.name}")
