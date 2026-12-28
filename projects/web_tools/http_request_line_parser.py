"""HTTP request line parser • Example input: GET /docs HTTP/1.1"""

s = input().strip()

print(dict(zip(["method", "path", "protocol"], s.split())))
