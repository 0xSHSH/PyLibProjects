"""Fuel stop planner • Example input: 300 120 100 150 90"""

s = input().strip()
a = list(map(int, s.split()))
limit = a.pop(0)
left = limit
for i, d in enumerate(a):
    if d > limit:
        print("Impossible")
        break
    if d > left:
        print("Refuel before", i + 1)
        left = limit
    left -= d
print("Range left", left)
