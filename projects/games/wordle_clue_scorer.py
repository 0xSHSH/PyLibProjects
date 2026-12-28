"""Wordle clue scorer • Example input: apple/alley"""

import collections

s = input().strip()
x, y = s.split("/")
assert len(x) == len(y)
left = collections.Counter(a for a, b in zip(x, y) if a != b)
for a, b in zip(x, y):
    if a == b:
        print("G", end="")
    elif left[b]:
        left[b] -= 1
        print("Y", end="")
    else:
        print("-", end="")
