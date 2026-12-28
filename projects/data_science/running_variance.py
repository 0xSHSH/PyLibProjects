"""Running variance • Example input: 2 6 7 9"""

s = input().strip()
a = list(map(int, s.split()))
u = v = 0
for i, x in enumerate(a, 1):
    d = x - u
    u += d / i
    v += d * (x - u)
    print(i, round(v / i, 3))
