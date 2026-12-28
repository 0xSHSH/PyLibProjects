"""Escape velocity mass and radius • Example input: 5.972e24 6371000"""

import math

s = input().strip()
x, y = map(float, s.split())
print(round(math.sqrt(2 * 6.6743e-11 * x / y), 1))
