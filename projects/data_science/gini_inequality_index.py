"""Gini inequality index • Example input: 1 2 4 10"""

s = input().strip()
a = list(map(int, s.split()))
print(round(sum(abs(x - y) for x in a for y in a) / (2 * len(a) * sum(a)), 4))
