"""Impulse noise median repair • Example input: 1 2 3/3 255 2/4 3 1"""

import statistics

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
a[1][1] = statistics.median(v for r in a for v in r)
print(a)
