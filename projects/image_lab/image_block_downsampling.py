"""Image block downsampling • Example input: 1 2 3 4/5 6 7 8"""

import statistics

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
for i in range(0, len(a), 2):
    print(
        [
            statistics.mean(v for r in a[i : i + 2] for v in r[j : j + 2])
            for j in range(0, len(a[i]), 2)
        ]
    )
