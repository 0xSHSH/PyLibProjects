"""Stacked discount receipt • Example input: 1000 20 10"""

s = input().strip()
a = list(map(float, s.split()))
v = a[0]
for d in a[1:]:
    v *= 1 - d / 100
    print(round(v, 2))
