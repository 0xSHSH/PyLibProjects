"""Five number summary • Example input: 1 4 5 7 9 11"""

import statistics

s = input().strip()
a = list(map(int, s.split()))
print(min(a), statistics.quantiles(a, method="inclusive"), max(a))
