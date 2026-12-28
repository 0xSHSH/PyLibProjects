"""Memory pairs • Example input: A B A A C C"""

s = input().strip()
w = s.split()
print(sum(x == y for x, y in zip(w[::2], w[1::2])))
