"""Missing roll numbers • Example input: 1 3 4 7"""

s = input().strip()
a = list(map(int, s.split()))
print(sorted(set(range(1, max(a) + 1)) - set(a)))
