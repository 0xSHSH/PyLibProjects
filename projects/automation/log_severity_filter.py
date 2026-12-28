"""Log severity filter • Example input: INFO ok;ERROR missing;WARN slow"""

s = input().strip()

print([l for l in s.split(";") if l.startswith(("ERROR", "WARN"))])
