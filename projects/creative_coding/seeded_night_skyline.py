"""Seeded night skyline • Example input: 9"""

import random

s = input().strip()
n = int(s)
rng = random.Random(n)
h = [rng.randint(1, 12) for _ in range(23)]
for y in reversed(range(12)):
    print("".join("▣ " if t > y else "  " for t in h))
