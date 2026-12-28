"""Goal progress bar • Example input: 67 100"""

s = input().strip()
x, y = map(float, s.split())
k = max(0, min(20, int(20 * x / y)))
print("█" * k + "░" * (20 - k), f"{x/y:.1%}")
