"""Sample bootstrap mean range • Example input: 1 4 8 9"""

import statistics
import random

s = input().strip()
a = list(map(int, s.split()))
rng = random.Random(15)
r = sorted(statistics.mean(rng.choices(a, k=len(a))) for _ in range(1000))
print(r[25], r[974])
