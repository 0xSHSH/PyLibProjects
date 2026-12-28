"""Maximum drawdown • Example input: 100 125 80 130"""

s = input().strip()
a = list(map(float, s.split()))
peak = a[0]
dd = 0
for v in a:
    peak = max(peak, v)
    dd = max(dd, 1 - v / peak)
print(f"{dd:.2%}")
