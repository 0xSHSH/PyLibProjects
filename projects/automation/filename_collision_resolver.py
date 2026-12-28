"""Filename collision resolver • Example input: a.txt a.txt a.txt"""

import pathlib

s = input().strip()
w = s.split()
used = set()
for f in w:
    p = pathlib.Path(f)
    n = 1
    while f in used:
        f = f"{p.stem}_{n}{p.suffix}"
        n += 1
    used.add(f)
    print(f)
