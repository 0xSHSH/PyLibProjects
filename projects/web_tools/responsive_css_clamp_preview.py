"""Responsive CSS clamp preview • Example input: 1440 4"""

s = input().strip()
x, y = map(float, s.split())
print(f"{min(64,max(16,x*y/100)):.1f}px")
