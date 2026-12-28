"""JSON schema sketch • Example input: {"id":3,"active":true}"""

import json

s = input().strip()

print({k: type(v).__name__ for k, v in json.loads(s).items()})
