"""Diamond stencil • Example input: 6"""

s = input().strip()
n = int(s)
for i in range(1 - n, n):
    print(" " * abs(i) + "*" * (2 * (n - abs(i)) - 1))
