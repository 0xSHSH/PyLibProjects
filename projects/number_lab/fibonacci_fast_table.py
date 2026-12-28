"""Fibonacci fast table • Example input: 12"""

s = input().strip()
n = int(s)
x, y = 0, 1
for i in range(n):
    print(i, x)
    x, y = y, x + y
