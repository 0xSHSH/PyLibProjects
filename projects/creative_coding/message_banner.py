"""Message banner • Example input: HELLO"""

s = input().strip()

r = "+" + "-" * (len(s) + 2) + "+"
print(r, "| " + s + " |", r, sep="\n")
