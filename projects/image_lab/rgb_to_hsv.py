"""RGB to HSV • Example input: 30 200 150"""

import colorsys

s = input().strip()
a = list(map(int, s.split()))
print([round(x, 3) for x in colorsys.rgb_to_hsv(*(v / 255 for v in a))])
