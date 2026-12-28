"""Lights out switches • Example input: 0 2 4"""

s = input().strip()
a = list(map(int, s.split()))
r = [1] * 5
for x in a:
    for i in range(max(0, x - 1), min(x + 2, 5)):
        r[i] ^= 1
print(r)
