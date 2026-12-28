"""Book completion days • Example input: 356 22"""

import math

s = input().strip()
x, y = map(int, s.split())
for d in range(math.ceil(x / y)):
    print("Day", d + 1, "through page", min(x, (d + 1) * y))
