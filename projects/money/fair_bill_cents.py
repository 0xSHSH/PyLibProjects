"""Fair bill cents • Example input: 1001 3"""

s = input().strip()
x, y = map(int, s.split())
print([x // y + (i < x % y) for i in range(y)])
