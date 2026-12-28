"""Majority vote • Example input: 2 1 2 3 2 2"""

import collections

s = input().strip()
a = list(map(int, s.split()))
v = collections.Counter(a).most_common(1)[0]
print(v[0] if v[1] > len(a) / 2 else "No majority")
