"""Base64 transport encoder • Example input: Hello web"""

import base64

s = input().strip()

print(base64.b64encode(s.encode()).decode())
