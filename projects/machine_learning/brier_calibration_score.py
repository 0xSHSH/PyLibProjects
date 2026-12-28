"""Brier calibration score • Example input: 0.9 0.5 0.8"""

import statistics

s = input().strip()
a = list(map(float, s.split()))
print(round(statistics.mean((1 - x) ** 2 for x in a), 4))
