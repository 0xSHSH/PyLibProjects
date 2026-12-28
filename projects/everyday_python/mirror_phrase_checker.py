"""Mirror phrase checker • Example input: Never odd or even"""

s = input().strip()

v = "".join(c for c in s.casefold() if c.isalnum())
print(v == v[::-1])
