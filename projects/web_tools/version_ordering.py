"""Version ordering • Example input: 1.10.1 1.9.4 1.0.0"""

s = input().strip()
w = s.split()
print(sorted(w, key=lambda v: tuple(map(int, v.split(".")))))
