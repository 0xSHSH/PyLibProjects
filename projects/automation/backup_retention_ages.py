"""Backup retention ages • Example input: 0 1 3 7 14 15 21 30 31"""

s = input().strip()
a = list(map(int, s.split()))
print([d for d in a if d < 7 or d % 7 == 0 and d <= 28 or d % 30 == 0])
