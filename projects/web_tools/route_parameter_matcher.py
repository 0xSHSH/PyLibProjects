"""Route parameter matcher • Example input: /users/45/orders/3"""

import re

s = input().strip()

r = re.fullmatch(r"/users/(\d+)/orders/(\d+)", s)
print(r.groups() if r else "404")
