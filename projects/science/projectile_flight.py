"""Projectile flight • Example input: 25 45"""

import math

s = input().strip()
a = list(map(float, s.split()))
v, d = a
r = math.radians(d)
t = 2 * v * math.sin(r) / 9.81
print("Time", round(t, 3), "Range", round(v * math.cos(r) * t, 3))
