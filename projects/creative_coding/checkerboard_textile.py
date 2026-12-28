"""Checkerboard textile • Example input: 8 6"""

s = input().strip()
x, y = map(int, s.split())
for j in range(y):
    print("".join(["██", "░░"][(i + j) % 2] for i in range(x)))
