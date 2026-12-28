"""Moving average trend • Example input: 12 14 15 9 13"""

import statistics

s = input().strip()
a = list(map(float, s.split()))
print([round(statistics.mean(a[i : i + 3]), 2) for i in range(len(a) - 2)])
