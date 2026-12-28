"""Reading time at 220 wpm • Example input: How long will this take"""

import math

s = input().strip()
w = s.split()
print(f"{math.ceil(len(w)*60/220)} seconds")
