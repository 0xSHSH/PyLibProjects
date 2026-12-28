"""Bus seats needed • Example input: 143 32"""

import math

s = input().strip()
x, y = map(int, s.split())
print(f"{math.ceil(x/y)} buses, {-x%y} empty seats")
