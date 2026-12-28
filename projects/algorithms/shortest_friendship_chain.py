"""Shortest friendship chain • Example input: AD AB BC CD AC"""

s = input().strip()
w = s.split()
start, end = w.pop(0)
q = [[start]]
seen = {start}
for path in q:
    if path[-1] == end:
        print(path)
        break
    for u, v in w:
        if u == path[-1] and v not in seen:
            q.append(path + [v])
            seen.add(v)
else:
    print("Unreachable")
