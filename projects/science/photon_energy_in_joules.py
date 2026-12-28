"""Photon energy in joules • Example input: 500 1"""

s = input().strip()
x, y = map(float, s.split())
print(f"{6.62607015e-34*299792458*y/(x*1e-9):.4e}")
