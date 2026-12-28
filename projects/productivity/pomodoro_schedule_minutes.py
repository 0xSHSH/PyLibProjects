"""Pomodoro schedule minutes • Example input: 3 25"""

s = input().strip()
x, y = map(int, s.split())
for i in range(x):
    print(i + 1, i * (y + 5), i * (y + 5) + y)
