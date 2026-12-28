"""Maximum subarray sum • Example input: -2 1 -3 4 -1 2 1"""

s = input().strip()
a = list(map(int, s.split()))
best = end = a[0]
for x in a[1:]:
    end = max(x, end + x)
    best = max(end, best)
print(best)
