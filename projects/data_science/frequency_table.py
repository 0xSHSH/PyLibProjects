"""Frequency table • Example input: cat dog dog cat cat"""

import collections

s = input().strip()
w = s.split()
for x, n in collections.Counter(w).most_common():
    print(x, n, f"{n/len(w):.1%}")
