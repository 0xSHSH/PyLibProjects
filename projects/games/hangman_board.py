"""Hangman board • Example input: python/ptyzx"""

s = input().strip()
x, y = s.split("/")
print(" ".join(c if c in y else "_" for c in x), 6 - len(set(y) - set(x)))
