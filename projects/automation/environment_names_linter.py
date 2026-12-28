"""Environment names linter • Example input: DB_HOST my-key API_KEY"""

import re

s = input().strip()
w = s.split()
print([k for k in w if not re.fullmatch("[A-Z_][A-Z0-9_]*", k)] or "Valid")
