# Purge Empty Nested Folders with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import os

for r, dirs, _ in os.walk("data", False):
    for d in dirs:
        path = os.path.join(r, d)
        if not os.listdir(path):
            os.rmdir(path)
            print(f"Removed: {d}")
