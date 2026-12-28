"""Podium scores • Example input: 5 8 9 9 2"""

s = input().strip()
a = list(map(int, s.split()))
print(sorted(set(a), reverse=True)[:3])
