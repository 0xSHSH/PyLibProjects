"""Battery runtime • Example input: 5000 3.7 5 0.8"""

s = input().strip()
a = list(map(float, s.split()))
mah, v, w, eff = a
print(round(mah * v * eff / 1000 / w, 2), "hours")
