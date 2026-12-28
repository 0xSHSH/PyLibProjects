"""Perfect number detector • Example input: 28"""

s = input().strip()
n = int(s)
print(sum(i for i in range(1, n) if n % i == 0) == n)
