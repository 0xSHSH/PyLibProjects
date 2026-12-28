"""Spaced repetition dates • Example input: 2026-01-05"""

import datetime

s = input().strip()

print(
    [
        str(datetime.date.fromisoformat(s) + datetime.timedelta(days=d))
        for d in (1, 3, 7, 14, 30)
    ]
)
