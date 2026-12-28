"""Random walker canvas • Example input: 42"""

import random

s = input().strip()
n = int(s)
rng = random.Random(n)
x = y = 10
p = set()
for i in range(100):
    p.add((x, y))
    x = (x + rng.choice([-1, 1])) % 20
    y = (y + rng.choice([-1, 1])) % 20
for i in range(20):
    print("".join("*" if (j, i) in p else "." for j in range(20)))
