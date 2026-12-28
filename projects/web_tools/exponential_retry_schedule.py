"""Exponential retry schedule • Example input: 5 2"""

s = input().strip()
x, y = map(int, s.split())
print([min(60, y * 2**i) for i in range(x)])
