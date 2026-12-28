"""Margin versus markup • Example input: 80 100"""

s = input().strip()
x, y = map(float, s.split())
print(f"Margin {(y-x)/y:.2%} • Markup {(y-x)/x:.2%}")
