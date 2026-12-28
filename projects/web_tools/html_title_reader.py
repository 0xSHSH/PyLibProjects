"""HTML title reader • Example input: <title>My site</title>"""

import re

s = input().strip()

print(re.findall(r"<title>(.*?)</title>", s, re.I))
