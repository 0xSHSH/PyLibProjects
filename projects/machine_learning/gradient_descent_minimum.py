"""Gradient descent minimum • Example input: 9 0.1"""

s = input().strip()
a = list(map(float, s.split()))
x, rate = a
for i in range(12):
    x -= rate * 2 * (x - 3)
    print(i, round(x, 4))
