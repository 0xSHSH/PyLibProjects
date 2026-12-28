"""Sparkline generator • Example input: 3 4 6 2 8 4"""

s = input().strip()
a = list(map(int, s.split()))
print("".join("▁▂▃▄▅▆▇█"[int((v - min(a)) * 7 / max(1, max(a) - min(a)))] for v in a))
