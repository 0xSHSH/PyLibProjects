"""One hot encoder • Example input: red blue red green"""

s = input().strip()
w = s.split()
keys = sorted(set(w))
print(keys)
for t in w:
    print([int(t == k) for k in keys])
