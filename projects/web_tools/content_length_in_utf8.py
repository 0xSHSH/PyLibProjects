"""Content length in UTF8 • Example input: Hello 🌍"""

s = input().strip()

print(len(s.encode("utf8")))
