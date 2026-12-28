"""Increasing subsequence length • Example input: 3 4 1 5 2 6"""

import bisect

s = input().strip()
a = list(map(int, s.split()))
tails = []
for x in a:
    i = bisect.bisect_left(tails, x)
    tails[i : i + 1] = [x]
print(len(tails))
