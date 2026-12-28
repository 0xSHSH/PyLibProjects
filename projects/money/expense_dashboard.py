"""Expense dashboard • Example input: 30000 5000 12000 1000"""

s = input().strip()
a = list(map(int, s.split()))
income = a.pop(0)
print(
    "Spent", sum(a), "Remaining", income - sum(a), "Savings", f"{1-sum(a)/income:.1%}"
)
