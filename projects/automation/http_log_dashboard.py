"""HTTP log dashboard • Example input: 200 404 500 201 502"""

import collections

s = input().strip()
w = s.split()
print(dict(collections.Counter(c[0] + "xx" for c in w)))
