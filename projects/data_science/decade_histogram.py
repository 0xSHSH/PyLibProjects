"""Decade histogram • Example input: 12 14 35 27 37"""

import collections

s = input().strip()
a = list(map(int, s.split()))
print(sorted(collections.Counter(x // 10 * 10 for x in a).items()))
