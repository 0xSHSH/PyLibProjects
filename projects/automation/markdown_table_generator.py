"""Markdown table generator • Example input: Name,Age;Zee,21;Jan,25"""

import csv

s = input().strip()

rows = list(csv.reader(s.split(";")))
rows.insert(1, ["---"] * len(rows[0]))
for r in rows:
    print("| " + " | ".join(r) + " |")
