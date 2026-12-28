"""Posterize to four shades • Example input: 0 20 90 150 255"""

s = input().strip()
a = list(map(int, s.split()))
print([round(x / 85) * 85 for x in a])
