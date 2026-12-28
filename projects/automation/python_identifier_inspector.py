"""Python identifier inspector • Example input: class user_id 2name"""

import keyword

s = input().strip()
w = s.split()
print({v: v.isidentifier() and not keyword.iskeyword(v) for v in w})
