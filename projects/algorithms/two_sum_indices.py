"""Two sum indices • Example input: 9 2 7 11 15"""

s = input().strip()
a = list(map(int, s.split()))
t = a.pop(0)
seen = {}
for i, v in enumerate(a):
    if t - v in seen:
        print(seen[t - v], i)
        break
    seen[v] = i
else:
    print("No pair")
