"""Mastermind pegs • Example input: 1123/1211"""

import collections

s = input().strip()
x, y = s.split("/")
k = sum(a == b for a, b in zip(x, y))
print(
    k,
    "exact",
    sum((collections.Counter(x) & collections.Counter(y)).values()) - k,
    "misplaced",
)
