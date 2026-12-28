"""Gravity sandbox • Example input: 10 0 0.1"""

s = input().strip()
a = list(map(float, s.split()))
h, v, dt = a
for i in range(25):
    v -= 9.81 * dt
    h += v * dt
    if h < 0:
        h = -h
        v = -v * 0.75
    print(round(h, 2), "●".rjust(max(1, min(60, int(h * 3)))))
