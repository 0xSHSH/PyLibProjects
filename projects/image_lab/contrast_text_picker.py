"""Contrast text picker • Example input: ff9933"""

s = input().strip()

rgb = [v / 255 for v in bytes.fromhex(s)]
v = sum(
    k * (x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4)
    for k, x in zip([0.2126, 0.7152, 0.0722], rgb)
)
print("Black" if (v + 0.05) ** 2 > 1.05 * 0.05 else "White")
