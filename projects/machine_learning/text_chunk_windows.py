"""Text chunk windows • Example input: 1 2 3 4 5 6 7 8"""

s = input().strip()
a = list(map(int, s.split()))
print([a[i : i + 4] for i in range(0, len(a), 3)])
