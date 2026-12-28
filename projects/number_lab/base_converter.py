"""Base converter • Example input: 255 16"""

import string

s = input().strip()
x, y = map(int, s.split())
assert 2 <= y <= 36 and x >= 0
r = ""
while x:
    x, d = divmod(x, y)
    r = (string.digits + string.ascii_uppercase)[d] + r
print(r or "0")
