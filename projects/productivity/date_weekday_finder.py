"""Date weekday finder • Example input: 2026-01-01"""

import datetime

s = input().strip()

print(datetime.date.fromisoformat(s).strftime("%A"))
