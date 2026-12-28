"""Rectangle tile count in cm • Example input: 250 90"""

import math

s = input().strip()
x, y = map(int, s.split())
print(math.ceil(x / 30) * math.ceil(y / 30))
