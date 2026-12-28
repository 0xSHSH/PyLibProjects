"""Merge sort tree • Example input: 9 3 6 1"""

import heapq

s = input().strip()
a = list(map(int, s.split()))


def sort(v):
    if len(v) < 2:
        return v
    i = len(v) // 2
    r = list(heapq.merge(sort(v[:i]), sort(v[i:])))
    print(r)
    return r


print(sort(a))
