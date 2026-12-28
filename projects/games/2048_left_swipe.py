"""2048 left swipe • Example input: 2 2 4 4"""

s = input().strip()
a = list(map(int, s.split()))
q = [x for x in a if x]
r = []
while q:
    x = q.pop(0)
    if q and q[0] == x:
        x += q.pop(0)
    r.append(x)
print(r + [0] * (len(a) - len(r)))
