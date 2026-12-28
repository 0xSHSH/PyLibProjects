"""Three fold validator • Example input: A B C D E F"""

s = input().strip()
w = s.split()
for i in range(3):
    print("Hold out", w[i::3])
