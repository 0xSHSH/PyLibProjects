"""Polar coordinates • Example input: 3 4"""

import math

s = input().strip()
x, y = map(float, s.split())
print(round(math.hypot(x, y), 3), round(math.degrees(math.atan2(y, x)), 3))
