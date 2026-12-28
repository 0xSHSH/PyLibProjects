"""ISO time to UTC • Example input: 2025-12-12T09:00:00+05:30"""

import datetime

s = input().strip()

print(datetime.datetime.fromisoformat(s).astimezone(datetime.timezone.utc).isoformat())
