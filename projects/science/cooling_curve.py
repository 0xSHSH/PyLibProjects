"""Cooling curve • Example input: 90 20 0.15"""

import math

s = input().strip()
a = list(map(float, s.split()))
t, room, k = a
for i in range(11):
    print(i, round(room + (t - room) * math.exp(-k * i), 2))
