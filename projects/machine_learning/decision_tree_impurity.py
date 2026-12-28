"""Decision tree impurity • Example input: 4 6 2"""

s = input().strip()
a = list(map(int, s.split()))
print(round(1 - sum((v / sum(a)) ** 2 for v in a), 4))
