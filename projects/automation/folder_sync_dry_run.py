"""Folder sync dry run • Example input: a.txt b.txt/b.txt c.txt"""

s = input().strip()
x, y = s.split("/")
print(
    "Copy",
    sorted(set(x.split()) - set(y.split())),
    "Extra",
    sorted(set(y.split()) - set(x.split())),
)
