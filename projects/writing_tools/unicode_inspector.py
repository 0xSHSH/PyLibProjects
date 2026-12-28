"""Unicode inspector • Example input: Aé☀"""

import unicodedata

s = input().strip()

for c in s:
    print(f"U+{ord(c):04X}", unicodedata.name(c, "Unknown"))
