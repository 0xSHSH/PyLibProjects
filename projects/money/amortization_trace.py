"""Amortization trace • Example input: 1200 12 220"""

s = input().strip()
a = list(map(float, s.split()))
balance, rate, payment = a
for i in range(1, 121):
    balance = max(0, balance * (1 + rate / 1200) - payment)
    print(i, round(balance, 2))
    if not balance:
        break
