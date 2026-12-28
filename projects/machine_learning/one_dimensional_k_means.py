"""One dimensional K means • Example input: 1 2 3 20 21 24"""

import statistics

s = input().strip()
a = list(map(int, s.split()))
centers = [min(a), max(a)]
for _ in range(6):
    groups = {c: [] for c in centers}
    for x in a:
        groups[min(centers, key=lambda c: abs(c - x))].append(x)
    centers = [statistics.mean(v) for v in groups.values() if v]
print(groups)
