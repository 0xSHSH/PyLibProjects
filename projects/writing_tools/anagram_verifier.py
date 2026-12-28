"""Anagram verifier • Example input: listen/silent"""

s = input().strip()
x, y = s.split("/")
print(sorted(x.lower()) == sorted(y.lower()))
