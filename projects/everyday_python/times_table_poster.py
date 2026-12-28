"""Times table poster • Example input: 13"""

s = input().strip()
n = int(s)
for i in range(1, 13):
    print(f"{n} × {i} = {n*i}")
