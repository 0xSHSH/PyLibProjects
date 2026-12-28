"""Report card • Example input: 81 74 92 67"""

s = input().strip()
a = list(map(int, s.split()))
avg = sum(a) / len(a)
print(round(avg, 1), "Pass" if min(a) >= 40 else "Resit")
