"""Parallel resistors • Example input: 120 220 470"""

s = input().strip()
a = list(map(float, s.split()))
print(round(1 / sum(1 / v for v in a), 3))
