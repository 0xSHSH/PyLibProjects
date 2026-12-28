"""Image centroid • Example input: 1 0/0 3"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
total = sum(map(sum, a))
print(
    tuple(
        sum(v * (i, j)[k] for i, r in enumerate(a) for j, v in enumerate(r)) / total
        for k in (0, 1)
    )
)
