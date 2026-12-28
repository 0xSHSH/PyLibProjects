"""LRU cache simulator • Example input: A B C A D B"""

s = input().strip()
w = s.split()
cache = []
for t in w:
    print(t, "hit" if t in cache else "miss")
    if t in cache:
        cache.remove(t)
    cache = ([t] + cache)[:3]
