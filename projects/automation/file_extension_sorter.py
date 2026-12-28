"""File extension sorter • Example input: data.csv app.py view.py"""

import itertools
import pathlib

s = input().strip()
w = s.split()
for k, g in itertools.groupby(
    sorted(w, key=lambda x: pathlib.Path(x).suffix), lambda x: pathlib.Path(x).suffix
):
    print(k, list(g))
