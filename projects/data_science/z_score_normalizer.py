"""Z score normalizer • Example input: 1 2 3 9"""

import statistics

s = input().strip()
a = list(map(float, s.split()))
print([round((x - statistics.mean(a)) / statistics.pstdev(a), 3) for x in a])
