"""Percentage change • Example input: 70 98"""

s = input().strip()
x, y = map(float, s.split())
print(f"{(y-x)/x:.2%}")
