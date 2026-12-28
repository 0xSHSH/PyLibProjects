"""Fuel economy km per litre • Example input: 430 28"""

s = input().strip()
x, y = map(float, s.split())
print(round(x / y, 2))
