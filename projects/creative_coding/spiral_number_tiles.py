"""Spiral number tiles • Example input: 5"""

s = input().strip()
n = int(s)
a = [[0] * n for _ in range(n)]
x = y = dy = 0
dx = 1
for i in range(n * n):
    a[y][x] = i + 1
    if a[(y + dy) % n][(x + dx) % n]:
        dx, dy = -dy, dx
    x += dx
    y += dy
for r in a:
    print(*[f"{v:3}" for v in r])
