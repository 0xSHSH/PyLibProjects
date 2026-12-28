"""Link inventory • Example input: <a href="/docs">Read</a>"""

import re

s = input().strip()

print(re.findall(r'href="([^"]+)"', s))
