"""Sudoku solver • Example input: 1..4/.41./.14./4..1"""

import textwrap

s = input().strip()

b = s.replace("/", "")
if len(b) != 16 or set(b) - set("1234."):
    raise ValueError("Use four rows of 1–4 and dots")
units = [b[i:i+4] for i in range(0,16,4)] + [b[i::4] for i in range(4)]
units += [b[i:i+2] + b[i+4:i+6] for i in (0,2,8,10)]
for unit in units:
    digits = unit.replace(".", "")
    if len(set(digits)) != len(digits):
        raise ValueError("Conflicting Sudoku clues")


def solve(b):
    if "." not in b:
        return b
    i = b.index(".")
    for c in "1234":
        if any(
            c == v
            and (
                j // 4 == i // 4
                or j % 4 == i % 4
                or (j // 8, j % 4 // 2) == (i // 8, i % 4 // 2)
            )
            for j, v in enumerate(b)
        ):
            continue
        r = solve(b[:i] + c + b[i + 1 :])
        if r:
            return r


print(textwrap.fill(solve(b) or "None", 4))
