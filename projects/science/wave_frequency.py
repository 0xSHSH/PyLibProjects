"""Wave frequency • Example input: 340 0.85"""

s = input().strip()
x, y = map(float, s.split())
print(f"{x/y:.2f} Hz")
