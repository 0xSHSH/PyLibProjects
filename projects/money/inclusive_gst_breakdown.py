"""Inclusive GST breakdown • Example input: 1180 18"""

s = input().strip()
x, y = map(float, s.split())
base = x / (1 + y / 100)
print(round(base, 2), round(x - base, 2))
