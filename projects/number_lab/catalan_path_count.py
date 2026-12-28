"""Catalan path count • Example input: 7"""

import math

s = input().strip()
n = int(s)
print(math.comb(2 * n, n) // (n + 1))
