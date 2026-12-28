"""Monogram identicon • Example input: Shanmukh"""

import random

s = input().strip()

rng = random.Random(s)
for i in range(7):
    r = "".join(rng.choice("█░") for _ in range(4))
    print(r + r[-2::-1])
