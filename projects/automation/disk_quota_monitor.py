"""Disk quota monitor • Example input: 100 23 45 18"""

s = input().strip()
a = list(map(int, s.split()))
quota = a.pop(0)
used = sum(a)
print("Remaining", quota - used, "Warning" if used >= quota * 0.8 else "OK")
