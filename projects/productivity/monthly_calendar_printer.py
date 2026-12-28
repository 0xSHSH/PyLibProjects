"""Monthly calendar printer • Example input: 2028 2"""

import calendar

s = input().strip()
x, y = map(int, s.split())
print(calendar.month(x, y))
