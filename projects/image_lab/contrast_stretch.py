"""Contrast stretch • Example input: 50 100 150/110 120 180"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
v = sum(a, [])
lo = min(v)
hi = max(v)
print([[round(255 * (x - lo) / (hi - lo or 1)) for x in r] for r in a])
