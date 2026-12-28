"""Line difference viewer • Example input: a b c/a c d"""

import difflib

s = input().strip()
x, y = s.split("/")
print("\n".join(difflib.ndiff(x.split(), y.split())))
