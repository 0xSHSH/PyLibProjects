"""Download ETA MB Mbps • Example input: 1024 15"""

s = input().strip()
x, y = map(float, s.split())
print(round(x * 8 / y, 1), "seconds")
