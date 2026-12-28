"""Startup runway • Example input: 120000 17000"""

s = input().strip()
x, y = map(float, s.split())
print(f"{int(x//y)} full months • {x%y:.2f} remaining")
