"""URL path encoder • Example input: book two/अ"""

import urllib.parse

s = input().strip()

print(urllib.parse.quote(s))
