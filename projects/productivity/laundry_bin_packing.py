"""Laundry bin packing • Example input: 10 4 5 6 2 3"""

s = input().strip()
a = list(map(int, s.split()))
limit = a.pop(0)
bins = []
for x in sorted(a, reverse=True):
    assert 0 < x <= limit
    for b in bins:
        if sum(b) + x <= limit:
            b.append(x)
            break
    else:
        bins.append([x])
print(bins)
