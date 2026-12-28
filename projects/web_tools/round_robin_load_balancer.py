"""Round robin load balancer • Example input: 3 a b c d e"""

s = input().strip()
w = s.split()
n = int(w.pop(0))
print([w[i::n] for i in range(n)])
