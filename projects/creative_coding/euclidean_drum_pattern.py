"""Euclidean drum pattern • Example input: 5 13"""

s = input().strip()
x, y = map(int, s.split())
print("".join("X" if i * x % y < x else "-" for i in range(y)))
