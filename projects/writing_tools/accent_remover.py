"""Accent remover • Example input: café naïve"""

import unicodedata

s = input().strip()

print(
    "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
)
