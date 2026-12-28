"""Edit distance grid • Example input: kitten/sitting"""

s = input().strip()
x, y = s.split("/")
r = list(range(len(y) + 1))
for i, c in enumerate(x):
    p = r
    r = [i + 1]
    for j, d in enumerate(y):
        r.append(min(p[j + 1] + 1, r[j] + 1, p[j] + (c != d)))
    print(r)
print(r[-1])
