"""Binary dilation • Example input: 0 0 0/0 1 0/0 0 0"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
for i, r in enumerate(a):
    print(
        [
            max(
                v
                for row in a[max(0, i - 1) : i + 2]
                for v in row[max(0, j - 1) : j + 2]
            )
            for j in range(len(r))
        ]
    )
