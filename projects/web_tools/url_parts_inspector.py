"""URL parts inspector • Example input: https://example.org:8443/docs?a=1"""

import urllib.parse

s = input().strip()

r = urllib.parse.urlsplit(s)
print(r.scheme, r.hostname, r.port, r.path, r.query)
