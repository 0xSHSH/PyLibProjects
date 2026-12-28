"""Headline wrapper • Example input: A practical guide to Python for everyone"""

import textwrap

s = input().strip()

print(textwrap.fill(s, 16))
