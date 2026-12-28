"""Markdown heading outline • Example input: # Guide;## Tools;### Run"""

s = input().strip()

for h in s.split(";"):
    print("  " * (len(h) - len(h.lstrip("#"))) + h.lstrip("# "))
