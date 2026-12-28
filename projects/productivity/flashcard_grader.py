"""Flashcard grader • Example input: Paris=Paris;4=5;blue=Blue"""

s = input().strip()

pairs = [line.lower().split("=") for line in s.split(";")]
print(sum(x == y for x, y in pairs), "of", len(pairs))
