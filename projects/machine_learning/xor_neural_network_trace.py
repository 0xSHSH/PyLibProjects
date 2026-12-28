"""XOR neural network trace • Example input: 1 0"""

s = input().strip()
x, y = map(float, s.split())
h = [max(0, x - y), max(0, y - x)]
print("Hidden", h, "Output", sum(h))
