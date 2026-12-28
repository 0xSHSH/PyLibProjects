"""Longest unique words • Example input: red yellow yellow purple orange"""

s = input().strip()
w = s.split()
print(sorted(set(w), key=lambda v: (-len(v), v))[:3])
