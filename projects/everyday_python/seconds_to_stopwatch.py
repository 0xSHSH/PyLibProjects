"""Seconds to stopwatch • Example input: 3723"""

s = input().strip()
n = int(s)
print(f"{n//3600:02}:{n//60%60:02}:{n%60:02}")
