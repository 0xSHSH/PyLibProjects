"""Photo negative • Example input: 0 125 240/5 100 99"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print([[255 - v for v in r] for r in a])
