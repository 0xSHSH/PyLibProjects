"""Freelancer quote • Example input: 18 600 15"""

s = input().strip()
a = list(map(float, s.split()))
hours, rate, buffer = a
print(round(hours * rate * (1 + buffer / 100), 2))
