"""Crop aspect ratio calculator • Example input: 1920 1080 4 3"""

s = input().strip()
a = list(map(float, s.split()))
w, h, x, y = a
k = min(w / x, h / y)
print(int(k * x), int(k * y))
