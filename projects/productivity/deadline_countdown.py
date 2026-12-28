"""Deadline countdown • Example input: 2026-01-01 2026-02-12"""

import datetime

s = input().strip()

x, y = map(datetime.date.fromisoformat, s.split())
print((y - x).days, "days")
