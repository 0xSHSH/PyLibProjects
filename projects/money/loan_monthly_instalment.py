"""Loan monthly instalment • Example input: 100000 8 36"""

s = input().strip()
a = list(map(float, s.split()))
p, r, n = a
r /= 1200
print(round(p * r / (1 - (1 + r) ** -n) if r else p / n, 2))
