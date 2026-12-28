"""Prediction RMSE • Example input: 10 11 12/9 12 15"""

import math
import statistics

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print(round(math.sqrt(statistics.mean((x - y) ** 2 for x, y in zip(*a))), 3))
