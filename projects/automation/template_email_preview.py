"""Template email preview • Example input: Ada,Rob,Mia"""

s = input().strip()

for name in s.split(","):
    print(f"Hello {name.strip()}, your report is ready.")
