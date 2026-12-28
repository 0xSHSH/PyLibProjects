"""Changelog grouping • Example input: fix:typo;feat:menu;fix:color"""

import collections

s = input().strip()

d = collections.defaultdict(list)
for row in s.split(";"):
    k, v = row.split(":", 1)
    d[k].append(v)
print(dict(d))
