"""Round robin tournament • Example input: Red Blue Gold Green"""

import itertools

s = input().strip()
w = s.split()
print(*itertools.combinations(w, 2), sep="\n")
