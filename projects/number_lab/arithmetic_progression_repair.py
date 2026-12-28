"""Arithmetic progression repair • Example input: 2 4 8 10"""

s = input().strip()
a = list(map(int, s.split()))
d = min(y - x for x, y in zip(a, a[1:]))
print(sorted(set(range(a[0], a[-1], d)) - set(a)))
