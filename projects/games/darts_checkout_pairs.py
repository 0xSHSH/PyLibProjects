"""Darts checkout pairs • Example input: 60"""

s = input().strip()
a = list(map(int, s.split()))
v = sorted({i * j for i in range(1, 21) for j in (1, 2, 3)} | {25, 50})
print([(x, a[0] - x) for x in v if a[0] - x in list(range(2, 41, 2)) + [50]])
