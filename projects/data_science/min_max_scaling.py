"""Min max scaling • Example input: 10 18 24"""

s = input().strip()
a = list(map(float, s.split()))
print([round((v - min(a)) / (max(a) - min(a)), 3) for v in a])
