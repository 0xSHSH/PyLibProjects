"""Outlier fence • Example input: 1 2 3 4 5 6 90"""

import statistics

s = input().strip()
a = list(map(float, s.split()))
l, _, h = statistics.quantiles(a, method="inclusive")
d = 1.5 * (h - l)
print([x for x in a if x < l - d or x > h + d])
