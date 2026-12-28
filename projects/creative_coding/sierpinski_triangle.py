"""Sierpinski triangle • Example input: 16"""

s = input().strip()
n = int(s)
for i in range(n):
    print(" " * (n - i) + "".join("* " if j & i == j else "  " for j in range(i + 1)))
