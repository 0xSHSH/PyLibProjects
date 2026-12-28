"""Sentence splitter • Example input: Hello! Next? End."""

import re

s = input().strip()

print(re.split(r"(?<=[.?!])\s+", s))
