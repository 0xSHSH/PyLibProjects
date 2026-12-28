"""Latency p95 nearest rank • Example input: 23 40 45 15 19 70"""

import math

s = input().strip()
a = list(map(int, s.split()))
print(sorted(a)[math.ceil(0.95 * len(a)) - 1])
