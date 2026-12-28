"""Bingo row checker • Example input: 1 2 3 4 5 2 4 5"""

s = input().strip()
w = s.split()
print(["X" if x in w[5:] else x for x in w[:5]])
