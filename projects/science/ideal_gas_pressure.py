"""Ideal gas pressure • Example input: 1 300 0.025"""

s = input().strip()
a = list(map(float, s.split()))
n, t, v = a
print(round(n * 8.314 * t / v, 2), "Pa")
