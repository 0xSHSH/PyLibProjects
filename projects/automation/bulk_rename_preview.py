"""Bulk rename preview • Example input: red.jpg blue.jpg"""

import pathlib

s = input().strip()
w = s.split()
for i, v in enumerate(w, 1):
    print(v, "→", f"photo_{i:03}" + pathlib.Path(v).suffix)
