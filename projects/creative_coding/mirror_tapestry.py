"""Mirror tapestry • Example input: abc"""

s = input().strip()

for i in range(1, len(s) + 1):
    print(s[:i] + s[:i][::-1])
