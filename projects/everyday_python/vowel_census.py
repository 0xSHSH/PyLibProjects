"""Vowel census • Example input: Mississippi"""

s = input().strip()

print({v: s.lower().count(v) for v in "aeiou"})
