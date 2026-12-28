"""Pixel art editor • Example input: ..RR../.RRRR./RRRRRR/.RRRR./..RR.."""

s = input().strip()

for row in s.split("/"):
    print(
        "".join({"R": "🟥", "B": "🟦", "G": "🟩", ".": "⬛"}.get(c, "⬜") for c in row)
    )
