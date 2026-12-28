"""Rose curve pixels • Example input: 5"""

import math

s = input().strip()
n = int(s)
g = [[" "] * 41 for _ in range(41)]
for i in range(1000):
    t = i * 0.01
    r = 19 * math.cos(n * t)
    g[20 + round(r * math.sin(t))][20 + round(r * math.cos(t))] = "*"
for r in g:
    print("".join(r))
