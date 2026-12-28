"""Prerequisite order • Example input: AB AC BD CD"""

s = input().strip()
w = s.split()
left = set("".join(w))
while left:
    ready = left - {v for u, v in w if u in left}
    if not ready:
        print("Cycle")
        break
    print(sorted(ready))
    left -= ready
