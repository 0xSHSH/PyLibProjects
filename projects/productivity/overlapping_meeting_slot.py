"""Overlapping meeting slot • Example input: 9 15 11 14"""

s = input().strip()
a = list(map(int, s.split()))
x, y, u, v = a
print((max(x, u), min(y, v)) if max(x, u) < min(y, v) else "No overlap")
