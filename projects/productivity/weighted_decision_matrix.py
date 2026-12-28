"""Weighted decision matrix • Example input: 3 2 8 6 5 10"""

s = input().strip()
a = list(map(float, s.split()))
x, y, a, b, c, d = a
print({"Option A": x * a + y * b, "Option B": x * c + y * d})
