"""Binomial fair coin probability • Example input: 10 4"""

import math

s = input().strip()
x, y = map(int, s.split())
print(math.comb(x, y) / 2**x)
