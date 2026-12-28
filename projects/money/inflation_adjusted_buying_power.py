"""Inflation adjusted buying power • Example input: 10000 6 5"""

s = input().strip()
a = list(map(float, s.split()))
p, r, n = a
print(round(p / (1 + r / 100) ** n, 2))
