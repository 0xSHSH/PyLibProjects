"""Horizontal edge map • Example input: 0 1 240 250/1 5 250 255"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print([[abs(y - x) for x, y in zip(r, r[1:])] for r in a])
