"""Duplicate line removal • Example input: one;two;one;three"""

s = input().strip()

print("\n".join(dict.fromkeys(s.split(";"))))
