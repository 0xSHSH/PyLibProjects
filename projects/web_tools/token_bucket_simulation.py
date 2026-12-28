"""Token bucket simulation • Example input: 0 0 0 0 2 4"""

s = input().strip()
a = list(map(int, s.split()))
tokens = 3
prev = 0
for t in a:
    tokens = min(3, tokens + t - prev)
    prev = t
    print("Allow" if tokens else "Wait")
    tokens = max(tokens - 1, 0)
