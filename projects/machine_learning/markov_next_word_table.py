"""Markov next word table • Example input: red bird red fox red bird"""

import collections

s = input().strip()
w = s.split()
for k in sorted(set(w[:-1])):
    print(k, collections.Counter(y for x, y in zip(w, w[1:]) if x == k).most_common(1))
