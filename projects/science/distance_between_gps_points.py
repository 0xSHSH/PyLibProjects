"""Distance between GPS points • Example input: 28.6 77.2 19.07 72.87"""

import math

s = input().strip()
a = list(map(float, s.split()))
x, y, u, v = map(math.radians, a)
h = math.sin((x - u) / 2) ** 2 + math.cos(x) * math.cos(u) * math.sin((y - v) / 2) ** 2
print(round(12742 * math.asin(math.sqrt(min(h, 1))), 2), "km")
