"""Sliding window maximum sums • Example input: 3 2 4 6 1 8"""

s = input().strip()
a = list(map(int, s.split()))
k = a.pop(0)
print(max((sum(a[i : i + k]), i) for i in range(len(a) - k + 1)))
