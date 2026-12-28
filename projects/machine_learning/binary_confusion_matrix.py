"""Binary confusion matrix • Example input: 111000/101010"""

import collections

s = input().strip()
x, y = s.split("/")
print(dict(collections.Counter(a + b for a, b in zip(x, y))))
