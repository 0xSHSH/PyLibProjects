"""Traffic ring simulation • Example input: 1 0 1 1 0 0 0 1"""

s = input().strip()
a = list(map(int, s.split()))
for _ in range(12):
    print("".join("🚗" if v else "·" for v in a))
    a = [
        int(bool(v and a[(i + 1) % len(a)] or not v and a[i - 1]))
        for i, v in enumerate(a)
    ]
