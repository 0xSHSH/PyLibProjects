"""Recurring deposit projection • Example input: 1000 6 24"""

s = input().strip()
a = list(map(float, s.split()))
p, r, n = a
v = 0
for _ in range(int(n)):
    v = v * (1 + r / 1200) + p
print(round(v, 2))
