"""Horner polynomial evaluator • Example input: 3 1 -2 4"""

s = input().strip()
a = list(map(int, s.split()))
v = 0
for c in a[1:]:
    v = v * a[0] + c
print(v)
