"""Weighted mean score • Example input: 80 90 75/2 3 5"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print(sum(x * y for x, y in zip(*a)) / sum(a[1]))
