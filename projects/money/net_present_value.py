"""Net present value • Example input: 8 -1000 600 700"""

s = input().strip()
a = list(map(float, s.split()))
r = a.pop(0) / 100
print(round(sum(v / (1 + r) ** i for i, v in enumerate(a)), 2))
