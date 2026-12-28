"""Resume keyword coverage • Example input: python sql docker/python docker git"""

s = input().strip()

a, b = map(lambda t: set(t.lower().split()), s.split("/"))
print(f"{len(a&b)/len(a):.0%}", sorted(a - b))
