"""Word pair frequencies • Example input: to be or not to be"""

import collections

s = input().strip()
w = s.split()
print(collections.Counter(zip(w, w[1:])).most_common())
