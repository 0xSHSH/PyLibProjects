"""Alternating team picker • Example input: Mo Li Kim Pat Sal"""

s = input().strip()
w = s.split()
print({"Blue": w[::2], "Gold": w[1::2]})
