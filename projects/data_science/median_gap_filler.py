"""Median gap filler • Example input: 4 NA 6 NA 9"""

import statistics

s = input().strip()
w = s.split()
v = statistics.median([float(x) for x in w if x != "NA"])
print([v if x == "NA" else float(x) for x in w])
