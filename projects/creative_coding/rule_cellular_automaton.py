"""Rule cellular automaton • Example input: 90"""

s = input().strip()
n = int(s)
r = "0" * 25 + "1" + "0" * 25
for _ in range(24):
    print(r.replace("0", " ").replace("1", "█"))
    v = "0" + r + "0"
    r = "".join(str(n >> int(v[i : i + 3], 2) & 1) for i in range(51))
