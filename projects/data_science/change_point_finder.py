"""Change point finder • Example input: 2 3 4 50 49"""

s = input().strip()
a = list(map(int, s.split()))
print(max(range(1, len(a)), key=lambda i: abs(a[i] - a[i - 1])))
