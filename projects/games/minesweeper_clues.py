"""Minesweeper clues • Example input: *../..*/..."""

s = input().strip()

g = s.split("/")
for i, r in enumerate(g):
    print(
        "".join(
            (
                "*"
                if c == "*"
                else str(
                    sum(
                        row[max(0, j - 1) : j + 2].count("*")
                        for row in g[max(i - 1, 0) : i + 2]
                    )
                )
            )
            for j, c in enumerate(r)
        )
    )
