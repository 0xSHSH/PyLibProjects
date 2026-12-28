"""Josephus elimination • Example input: 9 3"""

s = input().strip()
a = list(map(int, s.split()))
n, k = a
r = list(range(1, n + 1))
i = 0
while r:
    i = (i + k - 1) % len(r)
    print(r.pop(i))
