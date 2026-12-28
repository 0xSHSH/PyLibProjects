"""Bowling frame scorer • Example input: 10 7 3 9 0 10 0 8 8 2 0 6 10 10 10 8 1"""

s = input().strip()
a = list(map(int, s.split()))
i = 0
score = 0
for _ in range(10):
    score += sum(a[i : i + 3] if sum(a[i : i + 2]) >= 10 else a[i : i + 2])
    i += 1 if a[i] == 10 else 2
print(score)
