"""Round robin CPU trace • Example input: 2 5 3 1"""

s = input().strip()
a = list(map(int, s.split()))
k = a.pop(0)
assert k > 0
while max(a) > 0:
    for i, t in enumerate(a):
        if t > 0:
            print(i, min(t, k))
            a[i] -= k
