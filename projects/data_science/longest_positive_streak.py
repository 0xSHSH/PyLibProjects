"""Longest positive streak • Example input: 1 1 0 1 1 1"""

import itertools

s = input().strip()
a = list(map(int, s.split()))
print(max([len(list(g)) for k, g in itertools.groupby(a) if k > 0] or [0]))
