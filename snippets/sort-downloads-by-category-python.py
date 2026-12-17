# Sort Downloads into Categories with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
from pathlib import Path
import shutil
CATS = {"pdf": "Docs", "png": "Media"}
for p in Path("downloads").iterdir():
    cat = CATS.get(p.suffix.lstrip("."))
    if cat and p.is_file():
        dest = Path("downloads") / cat
        dest.mkdir(exist_ok=True)
        shutil.move(p, dest / p.name)
