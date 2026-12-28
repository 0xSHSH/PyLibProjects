"""Birthday candle digits • Example input: 100"""

import collections

s = input().strip()
n = int(s)
print(dict(collections.Counter(str(n))))
