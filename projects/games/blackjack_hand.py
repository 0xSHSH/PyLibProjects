"""Blackjack hand • Example input: A 8 A"""

s = input().strip()
w = s.split()
n = sum(11 if c == "A" else 10 if c in ["K", "Q", "J"] else int(c) for c in w)
for _ in range(w.count("A")):
    if n > 21:
        n -= 10
print(n, "Bust" if n > 21 else "In play")
