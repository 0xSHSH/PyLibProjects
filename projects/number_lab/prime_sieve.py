"""Prime sieve • Example input: 60"""

s = input().strip()
n = int(s)
a = [True] * (n + 1)
for i in range(2, n + 1):
    if a[i]:
        print(i, end=" ")
        for j in range(i * i, n + 1, i):
            a[j] = False
