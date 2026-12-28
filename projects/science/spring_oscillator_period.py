"""Spring oscillator period • Example input: 2 18"""

import math

s = input().strip()
x, y = map(float, s.split())
print(round(2 * math.pi * math.sqrt(x / y), 4))
