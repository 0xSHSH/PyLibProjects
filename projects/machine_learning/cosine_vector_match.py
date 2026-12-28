"""Cosine vector match • Example input: 1 1 0/1 2 3"""

import math

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print(round(sum(x * y for x, y in zip(*a)) / math.prod(math.hypot(*v) for v in a), 4))
