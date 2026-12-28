"""RGB to luminance • Example input: 255 128 0"""

s = input().strip()
a = list(map(int, s.split()))
print(round(sum(x * y for x, y in zip(a, [0.2126, 0.7152, 0.0722])), 2))
