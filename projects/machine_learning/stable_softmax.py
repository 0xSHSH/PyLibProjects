"""Stable softmax • Example input: 1001 1002 1003"""

import math

s = input().strip()
a = list(map(float, s.split()))
v = [math.exp(x - max(a)) for x in a]
print([round(x / sum(v), 4) for x in v])
