"""Habit weekly report • Example input: 1 1 0 1 0 1 1"""

import statistics

s = input().strip()
a = list(map(int, s.split()))
for i in range(0, len(a), 7):
    print("Week", 1 + i // 7, f"{statistics.mean(a[i:i+7]):.0%}")
