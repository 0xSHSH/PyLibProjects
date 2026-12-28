"""Hex rainbow palette • Example input: 8"""

import colorsys

s = input().strip()
n = int(s)
for i in range(n):
    print(
        "#%02x%02x%02x"
        % tuple(round(c * 255) for c in colorsys.hsv_to_rgb(i / n, 0.75, 1))
    )
