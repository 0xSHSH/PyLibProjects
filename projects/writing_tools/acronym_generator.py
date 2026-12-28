"""Acronym generator • Example input: National Institute of Design"""

s = input().strip()
w = s.split()
print("".join(t[0].upper() for t in w if t.lower() not in ["of", "and", "the"]))
