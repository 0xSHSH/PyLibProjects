"""Cost per million tokens • Example input: 2000 500 3 10"""

s = input().strip()
a = list(map(float, s.split()))
i, o, r, t = a
print((i * r + o * t) / 1e6)
