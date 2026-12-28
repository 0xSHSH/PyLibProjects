"""Lissajous canvas • Example input: 3 4"""

import math

s = input().strip()
x, y = map(int, s.split())
p = {
    (round(20 * math.sin(x * i / 100)), round(9 * math.cos(y * i / 100)))
    for i in range(629)
}
for i in range(-9, 10):
    print("".join("o" if (j, i) in p else " " for j in range(-20, 21)))
