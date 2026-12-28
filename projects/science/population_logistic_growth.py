"""Population logistic growth • Example input: 50 0.2 500"""

s = input().strip()
a = list(map(float, s.split()))
p, r, k = a
for i in range(15):
    print(i, round(p, 1))
    p += r * p * (1 - p / k)
