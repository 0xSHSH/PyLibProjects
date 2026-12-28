"""Roman numeral engraver • Example input: 1994"""

s = input().strip()
n = int(s)
assert 0 < n < 4000
for d, k in zip(
    [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1],
    "M CM D CD C XC L XL X IX V IV I".split(),
):
    q, n = divmod(n, d)
    print(k * q, end="")
