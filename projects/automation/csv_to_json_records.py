"""CSV to JSON records • Example input: city,pop;Pune,12;Delhi,30"""

import json
import csv

s = input().strip()

print(json.dumps(list(csv.DictReader(s.split(";")))))
