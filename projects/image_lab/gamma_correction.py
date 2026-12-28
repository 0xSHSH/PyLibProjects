"""Gamma correction • Example input: 0 32 64 128 255"""

s = input().strip()
a = list(map(int, s.split()))
print([round(255 * (v / 255) ** (1 / 2.2)) for v in a])
