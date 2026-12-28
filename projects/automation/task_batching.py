"""Task batching • Example input: 3 a b c d e f g"""

s = input().strip()
w = s.split()
n = int(w.pop(0))
print([w[i : i + n] for i in range(0, len(w), n)])
