"""Cash flow minimum buffer • Example input: -30 -20 80 -40"""

import itertools

s = input().strip()
a = list(map(int, s.split()))
print(max(0, -min(itertools.accumulate(a))))
