"""Tracking parameter cleanup • Example input: https://example.org/?utm_source=mail&id=7"""

import urllib.parse

s = input().strip()

u = urllib.parse.urlsplit(s)
q = [(k, v) for k, v in urllib.parse.parse_qsl(u.query) if not k.startswith("utm_")]
print(u._replace(query=urllib.parse.urlencode(q)).geturl())
