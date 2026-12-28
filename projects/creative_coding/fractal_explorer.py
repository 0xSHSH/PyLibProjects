"""Fractal explorer • Example input: 25"""

s = input().strip()
n = int(s)
for y in range(-12, 13):
    r = ""
    for x in range(-40, 20):
        z = 0
        for i in range(n):
            z = z * z + complex(x / 19, y / 11)
            if abs(z) > 2:
                break
        r += " .:-=+*#%@"[i * 9 // max(1, n - 1)]
    print(r)
