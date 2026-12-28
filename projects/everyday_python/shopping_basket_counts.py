"""Shopping basket counts • Example input: tea rice tea corn"""

import collections

s = input().strip()
w = s.split()
print(dict(collections.Counter(w)))
