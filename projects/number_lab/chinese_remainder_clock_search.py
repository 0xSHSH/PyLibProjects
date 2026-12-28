"""Chinese remainder clock search • Example input: 3 2 5 4"""

import math

s = input().strip()
a = list(map(int, s.split()))
m, r, n, t = a
print(next((i for i in range(r, math.lcm(m, n), m) if i % n == t), "No match"))
