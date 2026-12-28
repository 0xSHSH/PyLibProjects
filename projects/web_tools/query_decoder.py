"""Query decoder • Example input: tag=py&tag=web&q=hello+there"""

import urllib.parse

s = input().strip()

print(urllib.parse.parse_qs(s))
