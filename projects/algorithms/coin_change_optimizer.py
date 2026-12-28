"""Coin change optimizer • Example input: 17 1 5 8"""

import math

s = input().strip()
a = list(map(int, s.split()))
n = a.pop(0)
d = [0] + [math.inf] * n
for i in range(1, n + 1):
    d[i] = min([d[i - c] + 1 for c in a if 0 < c <= i] + [math.inf])
print(d[n])
