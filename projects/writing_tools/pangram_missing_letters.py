"""Pangram missing letters • Example input: Quick brown fox jumps over the dog"""

import string

s = input().strip()

print("".join(sorted(set(string.ascii_lowercase) - set(s.lower()))) or "Complete")
