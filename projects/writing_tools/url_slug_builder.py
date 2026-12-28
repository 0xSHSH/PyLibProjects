"""URL slug builder • Example input: My First Post!"""

import re

s = input().strip()

print(re.sub("[^a-z0-9]+", "-", s.lower()).strip("-"))
