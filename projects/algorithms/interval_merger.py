"""Interval merger • Example input: 1 3/2 6/9 12"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
out = []
for x, y in sorted(a):
    if out and x <= out[-1][1]:
        out[-1][1] = max(out[-1][1], y)
    else:
        out.append([x, y])
print(out)
