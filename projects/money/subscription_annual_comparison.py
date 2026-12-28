"""Subscription annual comparison • Example input: 299 2599"""

s = input().strip()
x, y = map(float, s.split())
print(f"Annual plan saves {x*12-y:.2f}")
