"""Name badge maker • Example input: Ada Lovelace"""

s = input().strip()
w = s.split()
print(f"{w[0]} • {''.join(t[0].upper() for t in w)}")
