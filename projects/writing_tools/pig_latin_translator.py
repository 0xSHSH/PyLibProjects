"""Pig Latin translator • Example input: apple tree"""

s = input().strip()
w = s.split()
for t in w:
    i = next((i for i, c in enumerate(t.lower()) if c in "aeiou"), len(t))
    print(t[i:] + t[:i] + ("ay" if i else "way"))
