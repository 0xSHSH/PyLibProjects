"""Word chain referee • Example input: cat tiger rabbit tap"""

s = input().strip()
w = s.split()
print(next((y for x, y in zip(w, w[1:]) if x[-1] != y[0]), "Valid"))
