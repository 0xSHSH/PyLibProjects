"""Email list extractor • Example input: Contact a@example.org or b@site.io"""

import re

s = input().strip()

print(re.findall(r"[\w.+-]+@[\w.-]+\.\w+", s))
