"""Team combination counter • Example input: 12 4"""

import math

s = input().strip()
x, y = map(int, s.split())
print(math.comb(x, y))
