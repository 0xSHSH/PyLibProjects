"""Bubble swap frames • Example input: 5 1 3 2"""

s = input().strip()
a = list(map(int, s.split()))
for end in range(len(a) - 1, 0, -1):
    for i in range(end):
        if a[i] > a[i + 1]:
            a[i], a[i + 1] = a[i + 1], a[i]
            print(a)
print("Sorted", a)
