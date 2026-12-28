"""Pagination planner • Example input: 103 20 6"""

import math

s = input().strip()
a = list(map(int, s.split()))
total, size, page = a
print(
    "Pages",
    math.ceil(total / size),
    "Slice",
    [(page - 1) * size, min(total, page * size)],
)
