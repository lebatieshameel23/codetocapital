# Archive Files Older Than 90 Days with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
from pathlib import Path
import shutil, time
dst = Path("archive")
dst.mkdir(exist_ok=True)
limit = time.time() - 90 * 86400
for f in Path("inbox").iterdir():
    if not f.is_file(): continue
    if f.stat().st_mtime < limit:
        shutil.move(f, dst / f.name)
print("archived stale files")
