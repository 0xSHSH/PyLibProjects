"""Threshold mask • Example input: 12 90 255/128 30 190"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print([[int(v >= 128) for v in r] for r in a])
