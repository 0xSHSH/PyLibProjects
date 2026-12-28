"""Activation comparison • Example input: -2 0 2"""

import math

s = input().strip()
a = list(map(float, s.split()))
for x in a:
    print(x, max(0, x), round(math.tanh(x), 3), round(1 / (1 + math.exp(-x)), 3))
