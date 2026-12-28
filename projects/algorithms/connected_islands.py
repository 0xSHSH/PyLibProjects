"""Connected islands • Example input: AB BC DE FG GE"""

s = input().strip()
w = s.split()
groups = []
for pair in w:
    g = set(pair)
    for other in groups[:]:
        if g & other:
            g.update(other)
            groups.remove(other)
    groups.append(g)
print([sorted(g) for g in groups])
