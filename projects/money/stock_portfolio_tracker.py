"""Stock portfolio tracker • Example input: 5 100 110/3 80 74"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
v = sum(q * p for q, p, c in a)
now = sum(q * c for q, p, c in a)
print(now, now - v, f"{now/v-1:.2%}")
