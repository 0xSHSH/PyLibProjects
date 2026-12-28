"""Image to ASCII art • Example input: 0 30 90 140/100 200 220 255"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
for row in a:
    print("".join(" .:-=+*#%@"[v * 9 // 255] for v in row))
