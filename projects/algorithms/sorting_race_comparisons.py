"""Sorting race comparisons • Example input: 7 2 8 4 1"""

s = input().strip()
a = list(map(int, s.split()))
b = a[:]
k = 0
for i in range(1, len(a)):
    j = i
    while j:
        k += 1
        if b[j] >= b[j - 1]:
            break
        b[j], b[j - 1] = b[j - 1], b[j]
        j -= 1
print(b, "Insertion", k, "Selection", len(a) * (len(a) - 1) // 2)
