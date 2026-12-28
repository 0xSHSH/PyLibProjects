"""Longest repeated character • Example input: abcccdee"""

import itertools

s = input().strip()

print(max(((len(list(g)), c) for c, g in itertools.groupby(s))))
