"""Hashtag index • Example input: Try #Python and #AI #python"""

import re

s = input().strip()

print(sorted(set(re.findall(r"#\w+", s.lower()))))
