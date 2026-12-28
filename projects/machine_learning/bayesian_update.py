"""Bayesian update • Example input: 0.1 0.8 0.2"""

s = input().strip()
a = list(map(float, s.split()))
p, t, f = a
print(round(p * t / (p * t + (1 - p) * f), 4))
