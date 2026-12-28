"""Run length packer • Example input: aaaaabbccccc"""

import itertools

s = input().strip()

print("".join(c + str(len(list(g))) for c, g in itertools.groupby(s)))
