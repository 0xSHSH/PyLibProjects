"""Break even units • Example input: 4000 150 70"""

import math

s = input().strip()
a = list(map(float, s.split()))
fixed, price, variable = a
print(math.ceil(fixed / (price - variable)) if price > variable else "No break even")
