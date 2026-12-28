"""Pascal triangle • Example input: 8"""

import math

s = input().strip()
n = int(s)
for i in range(n):
    print(*[math.comb(i, k) for k in range(i + 1)])
