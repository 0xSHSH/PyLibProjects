"""Counting sort histogram • Example input: 4 2 1 2"""

import collections

s = input().strip()
a = list(map(int, s.split()))
for i, n in sorted(collections.Counter(a).items()):
    print(i, "█" * n)
