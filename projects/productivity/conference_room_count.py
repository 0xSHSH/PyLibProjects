"""Conference room count • Example input: 9 12 11 14 12 16"""

import itertools

s = input().strip()
a = list(map(int, s.split()))
events = sorted((v, 1 if i % 2 == 0 else -1) for i, v in enumerate(a))
print(max(itertools.accumulate(v for t, v in events)))
