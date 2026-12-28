"""Half life remaining • Example input: 120 8 24"""

s = input().strip()
a = list(map(float, s.split()))
v, t, d = a
print(round(v * 2 ** (-d / t), 4))
