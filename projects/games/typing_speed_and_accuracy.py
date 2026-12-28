"""Typing speed and accuracy • Example input: 60/python code"""

import difflib

s = input().strip()
x, y = s.split("/")
t = int(x)
goal = "python code"
print(
    "WPM",
    round(len(y) * 12 / t, 1),
    "Match",
    round(difflib.SequenceMatcher(None, goal, y).ratio(), 3),
)
