"""Temperature dashboard Celsius • Example input: 21"""

s = input().strip()
x = float(s)
print(f"{x*1.8+32:.1f} °F • {x+273.15:.2f} K")
