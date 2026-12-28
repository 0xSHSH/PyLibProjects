"""Countdown in steps • Example input: 20 3"""

s = input().strip()
x, y = map(int, s.split())
print(list(range(x, 0, -abs(y))) + [0])
