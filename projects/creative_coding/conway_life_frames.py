"""Conway life frames • Example input: 4"""

import collections

s = input().strip()
n = int(s)
g = {(2, 1), (3, 2), (1, 3), (2, 3), (3, 3)}
for t in range(n):
    for y in range(8):
        print("".join("█" if (x, y) in g else "." for x in range(8)))
    counts = collections.Counter(
        (x + i, y + j)
        for x, y in g
        for i in range(-1, 2)
        for j in range(-1, 2)
        if i or j
    )
    g = {p for p, c in counts.items() if c == 3 or c == 2 and p in g}
    print()
