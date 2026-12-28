"""Foreground bounding box • Example input: 0 0 0/0 1 0/0 1 1"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
p = [(x, y) for y, r in enumerate(a) for x, v in enumerate(r) if v]
print([(min(t), max(t)) for t in zip(*p)] or "Empty")
