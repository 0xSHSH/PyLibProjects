"""Next warmer day • Example input: 72 68 75 71"""

s = input().strip()
a = list(map(int, s.split()))
stack = []
r = [0] * len(a)
for i, t in enumerate(a):
    while stack and t > a[stack[-1]]:
        j = stack.pop()
        r[j] = i - j
    stack.append(i)
print(r)
