"""Ignore pattern matcher • Example input: *.py a.py b.txt c.py"""

s = input().strip()
w = s.split()
import fnmatch

print(fnmatch.filter(w[1:], w[0]))
