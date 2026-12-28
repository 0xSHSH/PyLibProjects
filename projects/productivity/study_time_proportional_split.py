"""Study time proportional split • Example input: 120 3 2 1"""

s = input().strip()
a = list(map(int, s.split()))
n = a.pop(0)
print([round(n * v / sum(a), 1) for v in a])
