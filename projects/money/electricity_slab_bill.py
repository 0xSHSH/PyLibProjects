"""Electricity slab bill • Example input: 245"""

s = input().strip()
a = list(map(float, s.split()))
v = a[0]
print(3 * min(v, 100) + 5 * min(100, max(0, v - 100)) + 8 * max(0, v - 200))
