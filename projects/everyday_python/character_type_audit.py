"""Character type audit • Example input: A3 b!"""

s = input().strip()

print([sum(f(c) for c in s) for f in [str.isalpha, str.isdigit, str.isspace]])
