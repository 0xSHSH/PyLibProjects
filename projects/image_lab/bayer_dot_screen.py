"""Bayer dot screen • Example input: 100 120 140 160/70 90 130 240"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
for i, r in enumerate(a):
    print(
        "".join(
            "●" if x > [[32, 160], [224, 96]][i % 2][j % 2] else "."
            for j, x in enumerate(r)
        )
    )
