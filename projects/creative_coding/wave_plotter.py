"""Wave plotter • Example input: 3"""

import math

s = input().strip()
n = int(s)
for y in range(9, -10, -1):
    print(
        "".join(
            "*" if round(9 * math.sin(i * n * math.pi / 30)) == y else " "
            for i in range(61)
        )
    )
