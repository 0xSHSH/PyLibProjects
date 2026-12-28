"""Nearest neighbour enlargement • Example input: 1 0/0 1"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
for row in a:
    for _ in range(2):
        print([v for v in row for _ in range(2)])
