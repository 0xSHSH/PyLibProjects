"""Priority task queue • Example input: 2:mail 1:review 4:read"""

s = input().strip()
w = s.split()
print(sorted(w, key=lambda t: int(t.split(":")[0])))
