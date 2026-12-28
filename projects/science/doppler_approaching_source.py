"""Doppler approaching source • Example input: 440 20"""

s = input().strip()
x, y = map(float, s.split())
print(round(x * 343 / (343 - y), 2))
