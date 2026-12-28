"""Bracket validator • Example input: {[()]}"""

s = input().strip()

stack = []
for c in s:
    if c in "([{":
        stack.append(c)
    elif c in ")]}" and (not stack or "([{".index(stack.pop()) != ")]}".index(c)):
        print(False)
        break
else:
    print(not stack)
