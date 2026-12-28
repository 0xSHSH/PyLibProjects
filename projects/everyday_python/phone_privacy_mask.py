"""Phone privacy mask • Example input: 9876543210"""

s = input().strip()

print("*" * max(0, len(s) - 4) + s[-4:])
