"""Rainwater trapped • Example input: 3 0 2 0 4"""

s = input().strip()
a = list(map(int, s.split()))
print(sum(min(max(a[: i + 1]), max(a[i:])) - v for i, v in enumerate(a)))
