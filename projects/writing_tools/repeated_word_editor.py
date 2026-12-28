"""Repeated word editor • Example input: A very very fine day"""

import re

s = input().strip()

print(re.sub(r"\b(\w+)(?:\s+\1\b)+", r"\1", s, flags=re.I))
