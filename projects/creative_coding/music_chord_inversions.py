"""Music chord inversions • Example input: 60 64 67"""

s = input().strip()
a = list(map(int, s.split()))
for _ in range(len(a)):
    print(a)
    a.append(a.pop(0) + 12)
