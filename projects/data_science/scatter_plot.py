"""Scatter plot • Example input: 1 2/2 4/3 3/5 6"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
for y in reversed(range(10)):
    print("".join("●" if [x, y] in a else "." for x in range(10)))
