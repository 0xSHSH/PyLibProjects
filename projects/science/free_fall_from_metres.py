"""Free fall from metres • Example input: 100"""

import math

s = input().strip()
x = float(s)
t = math.sqrt(2 * x / 9.81)
print(round(t, 2), "seconds", round(9.81 * t, 2), "m/s")
