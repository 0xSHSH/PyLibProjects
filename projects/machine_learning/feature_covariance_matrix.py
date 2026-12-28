"""Feature covariance matrix • Example input: 2 3 4/7 6 9"""

import statistics

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
for r in a:
    print([round(statistics.covariance(r, t), 3) for t in a])
