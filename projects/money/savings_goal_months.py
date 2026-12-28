"""Savings goal months • Example input: 24000 3500"""

import math

s = input().strip()
x, y = map(float, s.split())
print(math.ceil(x / y))
