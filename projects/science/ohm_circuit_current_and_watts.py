"""Ohm circuit current and watts • Example input: 12 6"""

s = input().strip()
x, y = map(float, s.split())
print(f"{x/y:.2f} A {x*x/y:.2f} W")
