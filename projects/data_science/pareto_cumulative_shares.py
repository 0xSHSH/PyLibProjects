"""Pareto cumulative shares • Example input: 20 3 5 60 2"""

import itertools

s = input().strip()
a = list(map(int, s.split()))
print([round(x / sum(a), 3) for x in itertools.accumulate(sorted(a, reverse=True))])
