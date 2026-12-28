"""Uptime SLA minutes • Example input: 99.9 30"""

s = input().strip()
x, y = map(float, s.split())
print(round((100 - x) * y * 14.4, 3))
