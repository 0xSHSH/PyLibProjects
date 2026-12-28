"""Sandpile stabilizer • Example input: 60"""

import collections

s = input().strip()
n = int(s)
g = collections.Counter({(0, 0): n})
while max(g.values()) >= 4:
    (x, y), v = g.most_common(1)[0]
    g[x, y] -= 4
    for p in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:
        g[p] += 1
for i in range(-5, 6):
    print("".join(" ░▒█"[g[i, j]] for j in range(-5, 6)))
