"""Nearest FAQ retrieval • Example input: where to pay"""

s = input().strip()

docs = ["how to pay", "where to learn python", "when to renew"]
print(max(docs, key=lambda d: len(set(d.split()) & set(s.lower().split()))))
