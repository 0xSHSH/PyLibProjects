"""Pearson correlation • Example input: 1 2 3 4/4 6 7 10"""

import statistics

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print(round(statistics.correlation(*a), 4))
