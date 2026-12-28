"""Contingency table • Example input: AX AX BY AY BX"""

import collections

s = input().strip()
w = s.split()
for k in sorted({x[0] for x in w}):
    print(k, dict(collections.Counter(x[1] for x in w if x[0] == k)))
