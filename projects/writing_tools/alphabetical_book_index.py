"""Alphabetical book index • Example input: cat book bird apple"""

import itertools

s = input().strip()

for k, g in itertools.groupby(sorted(s.lower().split()), lambda t: t[0]):
    print(k, *g)
