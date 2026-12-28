"""Prime factor tree leaves • Example input: 756"""

s = input().strip()
n = int(s)
d = 2
while d * d <= n:
    if n % d:
        d += 1
    else:
        print(d)
        n //= d
if n > 1:
    print(n)
