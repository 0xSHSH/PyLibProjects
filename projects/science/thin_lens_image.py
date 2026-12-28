"""Thin lens image • Example input: 10 30"""

s = input().strip()
a = list(map(float, s.split()))
f, d = a
print("Infinity" if d == f else round(f * d / (d - f), 2))
