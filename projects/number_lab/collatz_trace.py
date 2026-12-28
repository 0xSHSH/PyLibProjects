"""Collatz trace • Example input: 27"""

s = input().strip()
n = int(s)
for i in range(500):
    print(n, end=" ")
    if n <= 1:
        break
    n = n // 2 if n % 2 == 0 else 3 * n + 1
