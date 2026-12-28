"""Alpha blend two rows • Example input: 255 0 120/50 60 90"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print([round(0.6 * x + 0.4 * y) for x, y in zip(*a)])
