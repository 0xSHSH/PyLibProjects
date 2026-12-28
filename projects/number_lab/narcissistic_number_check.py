"""Narcissistic number check • Example input: 153"""

s = input().strip()
n = int(s)
print(sum(int(c) ** len(s) for c in s) == n)
