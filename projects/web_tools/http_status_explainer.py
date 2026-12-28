"""HTTP status explainer • Example input: 429"""

s = input().strip()

from http import HTTPStatus

v = HTTPStatus(int(s))
print(v.phrase, v.description)
