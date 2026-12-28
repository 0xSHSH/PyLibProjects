"""Currency exchange spread • Example input: 500 83 81"""

s = input().strip()
a = list(map(float, s.split()))
amount, mid, offer = a
print("Received", amount * offer, "Spread cost", amount * (mid - offer))
