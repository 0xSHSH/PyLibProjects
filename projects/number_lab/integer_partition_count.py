"""Integer partition count • Example input: 15"""

s = input().strip()
n = int(s)
p = [1] + [0] * n
for i in range(1, n + 1):
    for j in range(i, n + 1):
        p[j] += p[j - i]
print(p[n])
