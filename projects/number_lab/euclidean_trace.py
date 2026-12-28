"""Euclidean trace • Example input: 252 105"""

s = input().strip()
x, y = map(int, s.split())
while y:
    print(x, y)
    x, y = y, x % y
print("GCD", x)
