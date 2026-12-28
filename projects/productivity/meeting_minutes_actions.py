"""Meeting minutes actions • Example input: Discuss design;TODO Sam review;TODO Jo build"""

s = input().strip()

print([x[5:] for x in s.split(";") if x.startswith("TODO ")])
