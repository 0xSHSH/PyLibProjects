"""Tic tac toe minimax • Example input: XX.OO...."""

s = input().strip()

if len(s)!=9 or set(s)-set("XO.") or s.count("X")!=s.count("O"):
    raise ValueError("Use nine cells with equal X and O counts and dots for empty cells")
import functools


@functools.cache
def score(b, c):
    for i, j, k in [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]:
        if b[i] == b[j] == b[k] != ".":
            return -1, None
    return max(
        [
            (-score(b[:i] + c + b[i + 1 :], "XO"[c == "X"])[0], i)
            for i, v in enumerate(b)
            if v == "."
        ]
        or [(0, None)]
    )


print("Outcome and best X index", score(s, "X"))
