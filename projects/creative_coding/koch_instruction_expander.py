"""Koch instruction expander • Example input: 2"""

s = input().strip()
n = int(s)
v = "F"
for _ in range(min(n, 5)):
    v = v.replace("F", "F+F--F+F")
print(v)
