"""Maze generator and solution • Example input: 7"""

import random

s = input().strip()
n = int(s)
rng = random.Random(n)
g = [list("#" * 15) for _ in range(15)]


def visit(x, y):
    g[x][y] = "."
    found = (x, y) == (13, 13)
    for i, j in rng.sample([(2, 0), (-2, 0), (0, 2), (0, -2)], 4):
        if 0 < x + i < 14 and 0 < y + j < 14 and g[x + i][y + j] == "#":
            ok = visit(x + i, y + j)
            g[x + i // 2][y + j // 2] = "*" if ok else "."
            found |= ok
    if found:
        g[x][y] = "*"
    return found


visit(1, 1)
for r in g:
    print("".join(r))
