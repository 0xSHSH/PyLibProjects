"""Quadratic roots • Example input: 1 -5 6"""

import cmath

s = input().strip()
a = list(map(float, s.split()))
a, b, c = a
d = cmath.sqrt(b * b - 4 * a * c)
print((-b + d) / (2 * a), (-b - d) / (2 * a))
