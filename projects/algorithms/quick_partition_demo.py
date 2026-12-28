"""Quick partition demo • Example input: 4 8 1 5 2"""

s = input().strip()
a = list(map(int, s.split()))
p = a[0]
print([x for x in a if x < p], [p] * a.count(p), [x for x in a if x > p])
