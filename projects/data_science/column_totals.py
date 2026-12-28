"""Column totals • Example input: 2 1 4/3 5 6"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print(list(map(sum, zip(*a))))
