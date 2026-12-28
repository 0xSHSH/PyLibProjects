"""Mirror horizontal image • Example input: 1 2 3/4 5 6"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print([r[::-1] for r in a])
