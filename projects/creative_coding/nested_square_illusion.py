"""Nested square illusion • Example input: 8"""

s = input().strip()
n = int(s)
for y in range(-n, n + 1):
    print("".join("░█"[max(abs(x), abs(y)) % 2] * 2 for x in range(-n, n + 1)))
