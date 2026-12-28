"""Dungeon treasure walk • Example input: RRUUL"""

s = input().strip()

x = y = 0
for c in s:
    x += (c == "R") - (c == "L")
    y += (c == "U") - (c == "D")
    print(x, y, "Treasure" if (x, y) == (2, 2) else "Walk")
