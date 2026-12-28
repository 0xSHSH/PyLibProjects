"""Rank with ties • Example input: 55 90 55 40"""

s = input().strip()
a = list(map(int, s.split()))
print([1 + sum(v > x for v in a) for x in a])
