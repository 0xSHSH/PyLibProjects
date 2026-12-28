"""Hex color unpacker • Example input: #ffaa22"""

s = input().strip()

print(tuple(bytes.fromhex(s.lstrip("#"))))
