"""Buoyancy force • Example input: 1000 0.02"""

s = input().strip()
x, y = map(float, s.split())
print(round(x * y * 9.81, 2))
