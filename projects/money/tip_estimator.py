"""Tip estimator • Example input: 840 12"""

s = input().strip()
x, y = map(float, s.split())
print(round(x * (1 + y / 100), 2))
