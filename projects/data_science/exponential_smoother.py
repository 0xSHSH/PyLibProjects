"""Exponential smoother • Example input: 100 110 150 90"""

s = input().strip()
a = list(map(float, s.split()))
v = a[0]
for x in a:
    v = 0.7 * v + 0.3 * x
    print(round(v, 2))
