"""Literal replacement preview • Example input: foo foo bar/foo/baz"""

s = input().strip()

x, y, z = s.split("/")
print(x.count(y), x.replace(y, z))
