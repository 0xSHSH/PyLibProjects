"""Repeating schedule LCM • Example input: 6 8 10"""

import math

s = input().strip()
a = list(map(int, s.split()))
print(math.lcm(*a))
