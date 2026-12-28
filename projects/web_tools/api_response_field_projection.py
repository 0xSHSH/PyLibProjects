"""API response field projection • Example input: [{"id":1},{"id":2}]"""

import json

s = input().strip()

print([row.get("id") for row in json.loads(s)])
