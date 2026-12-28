"""Digital root steps • Example input: 99999"""

s = input().strip()
n = int(s)
while n >= 10:
    n = sum(map(int, str(n)))
    print(n)
print("Root", n)
