"""Working days inclusive • Example input: 2026-02-01/2026-02-28"""

import datetime

s = input().strip()
x, y = s.split("/")
a, b = map(datetime.date.fromisoformat, [x, y])
print(
    sum((a + datetime.timedelta(days=i)).weekday() < 5 for i in range((b - a).days + 1))
)
