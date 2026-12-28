"""Packing checklist • Example input: keys phone ticket / phone keys"""

s = input().strip()
w = s.split()
i = w.index("/")
print("Missing", sorted(set(w[:i]) - set(w[i + 1 :])))
