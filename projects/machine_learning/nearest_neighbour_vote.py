"""Nearest neighbour vote • Example input: 6 1 2 3 8 9 12"""

s = input().strip()
a = list(map(int, s.split()))
q = a.pop(0)
v = sorted(enumerate(a), key=lambda t: abs(t[1] - q))[:3]
print("A" if sum(i < len(a) // 2 for i, x in v) >= 2 else "B")
