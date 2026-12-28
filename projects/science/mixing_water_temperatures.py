"""Mixing water temperatures • Example input: 2 80 3 15"""

s = input().strip()
a = list(map(float, s.split()))
m, t, n, u = a
print((m * t + n * u) / (m + n))
