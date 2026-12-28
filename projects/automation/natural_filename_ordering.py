"""Natural filename ordering • Example input: p10 p2 p1"""

import re

s = input().strip()
w = s.split()
print(
    sorted(
        w, key=lambda t: [int(c) if c.isdigit() else c for c in re.split(r"(\d+)", t)]
    )
)
