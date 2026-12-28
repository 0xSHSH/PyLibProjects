"""Exam target score • Example input: 72 60 80"""

s = input().strip()
a = list(map(float, s.split()))
current, weight, goal = a
print(round((100 * goal - current * weight) / (100 - weight), 2))
