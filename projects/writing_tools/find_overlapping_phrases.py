"""Find overlapping phrases • Example input: banana/ana"""

s = input().strip()
x, y = s.split("/")
print([i for i in range(len(x)) if x.startswith(y, i)])
