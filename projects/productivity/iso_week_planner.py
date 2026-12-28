"""ISO week planner • Example input: 2025-07-04"""

import datetime

s = input().strip()

day = datetime.date.fromisoformat(s)
for i in range(7):
    print(day + datetime.timedelta(days=i - day.weekday()))
