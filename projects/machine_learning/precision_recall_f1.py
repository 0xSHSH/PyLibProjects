"""Precision recall F1 • Example input: 8 2 4"""

s = input().strip()
a = list(map(int, s.split()))
tp, fp, fn = a
print(
    round(tp / (tp + fp), 3),
    round(tp / (tp + fn), 3),
    round(2 * tp / (2 * tp + fp + fn), 3),
)
