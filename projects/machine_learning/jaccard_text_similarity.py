"""Jaccard text similarity • Example input: green tea/green tea cake"""

s = input().strip()
x, y = s.split("/")
a, b = set(x.split()), set(y.split())
print(len(a & b) / len(a | b))
