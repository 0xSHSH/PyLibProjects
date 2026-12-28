"""Snell refraction from air • Example input: 45 1.5"""

import math

s = input().strip()
x, y = map(float, s.split())
z = math.sin(math.radians(x)) / y
print("Reflection" if abs(z) > 1 else round(math.degrees(math.asin(z)), 3))
