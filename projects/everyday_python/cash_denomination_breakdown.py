"""Cash denomination breakdown • Example input: 2876"""

s = input().strip()
n = int(s)
for d in [500, 200, 100, 50, 20, 10, 5, 2, 1]:
    q, n = divmod(n, d)
    if q:
        print(d, q)
