"""Solar system orbit snapshot • Example input: 120"""

s = input().strip()
x = float(s)
for planet, days in zip(
    ["Mercury", "Venus", "Earth", "Mars"], [88, 224.7, 365.25, 687]
):
    print(planet, round(x / days * 360 % 360, 1), "degrees")
