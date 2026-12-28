"""Connect four board • Example input: 1 2 1 3 1 4 1"""

s = input().strip()
a = list(map(int, s.split()))
g = [[] for _ in range(7)]
for i, c in enumerate(a):
    g[c - 1].append("XO"[i % 2])
for j in reversed(range(6)):
    print(*[(col + ["."] * 6)[j] for col in g])
