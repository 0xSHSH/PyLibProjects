"""Pendulum small angle period • Example input: 1.5"""

import math

s = input().strip()
x = float(s)
print(round(2 * math.pi * math.sqrt(x / 9.81), 4))
