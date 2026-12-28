"""Snakes and ladders replay • Example input: 3 4 2 6 5"""

s = input().strip()
a = list(map(int, s.split()))
p = 0
for d in a:
    p = {3: 14, 18: 7, 12: 25, 30: 8}.get(p + d, p + d)
    print(p)
