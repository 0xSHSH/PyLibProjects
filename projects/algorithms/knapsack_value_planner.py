"""Knapsack value planner • Example input: 6 0/2 5/3 7/4 10"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
n = a.pop(0)[0]
d = [0] * (n + 1)
for w, v in a:
    for i in range(n, w - 1, -1):
        d[i] = max(d[i], d[i - w] + v)
print(d[n])
