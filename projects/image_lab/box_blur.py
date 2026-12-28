"""Box blur • Example input: 0 0 0/0 255 0/0 0 0"""

import statistics

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
for i, r in enumerate(a):
    print(
        [
            round(
                statistics.mean(
                    v
                    for row in a[max(i - 1, 0) : i + 2]
                    for v in row[max(0, j - 1) : j + 2]
                )
            )
            for j in range(len(r))
        ]
    )
