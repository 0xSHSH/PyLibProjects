"""Dice poker hand • Example input: 3 3 3 2 2"""

import collections

s = input().strip()
a = list(map(int, s.split()))
print(
    {
        (5,): "Five",
        (2, 3): "Full house",
        (1, 4): "Four",
        (1, 1, 3): "Three",
        (1, 2, 2): "Two pairs",
        (1, 1, 1, 2): "Pair",
    }.get(tuple(sorted(collections.Counter(a).values())), "Distinct")
)
