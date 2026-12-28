"""Happy number cycle • Example input: 19"""

s = input().strip()
n = int(s)
seen = set()
while n not in seen and n != 1:
    seen.add(n)
    n = sum(int(i) ** 2 for i in str(n))
print(n == 1)
