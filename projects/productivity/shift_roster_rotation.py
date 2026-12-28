"""Shift roster rotation • Example input: Sam Lee Ana"""

import calendar

s = input().strip()
w = s.split()
for i in range(7):
    print(calendar.day_name[i], w[i % len(w)])
