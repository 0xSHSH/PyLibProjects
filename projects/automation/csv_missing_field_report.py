"""CSV missing field report • Example input: id,name;1,Ada;2,;3,Bob"""

import csv

s = input().strip()

for i, r in enumerate(csv.reader(s.split(";")), 1):
    print(i, [j for j, v in enumerate(r) if not v])
