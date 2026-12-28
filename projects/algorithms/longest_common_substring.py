"""Longest common substring • Example input: testing/nesting"""

import difflib

s = input().strip()
x, y = s.split("/")
print(difflib.SequenceMatcher(None, x, y, autojunk=False).find_longest_match())
