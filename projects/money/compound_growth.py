"""Compound growth • Example input: 5000 7 10"""

s = input().strip()
a = list(map(float, s.split()))
p, r, n = a
print(round(p * (1 + r / 100) ** n, 2))
