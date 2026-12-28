"""Circle rasterizer • Example input: 9"""

import math

s = input().strip()
n = int(s)
for y in range(-n, n + 1):
    print(
        "".join(
            "##" if abs(math.hypot(x, y) - n) < 0.5 else "  " for x in range(-n, n + 1)
        )
    )
