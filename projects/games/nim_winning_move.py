"""Nim winning move • Example input: 3 4 6"""

import functools
import operator

s = input().strip()
a = list(map(int, s.split()))
r = functools.reduce(operator.xor, a)
print([(i, v - rx) for i, v in enumerate(a) if (rx := v ^ r) < v] or "Losing position")
