"""Calendar leap rule • Example input: 2100"""

import calendar

s = input().strip()
n = int(s)
print(calendar.isleap(n))
