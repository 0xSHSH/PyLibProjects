"""Source import inventory • Example input: import math; import json as js"""

import ast

s = input().strip()

print([v.name for n in ast.parse(s).body if isinstance(n, ast.Import) for v in n.names])
