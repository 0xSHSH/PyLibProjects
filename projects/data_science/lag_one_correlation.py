"""Lag one correlation • Example input: 4 2 4 2 5 1"""

import statistics

s = input().strip()
a = list(map(int, s.split()))
print(round(statistics.correlation(a[1:], a[:-1]), 3))
