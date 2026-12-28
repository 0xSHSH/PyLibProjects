"""Sudoku solver • Example input: 1..4/.41./.14./4..1"""

import textwrap

s = input().strip()

b = s.replace("/", "")
assert len(b) == 16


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
