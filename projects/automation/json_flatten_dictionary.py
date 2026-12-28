"""JSON flatten dictionary • Example input: {"user":{"name":"Ada"},"id":1}"""

import json

s = input().strip()


def flat(d, p=""):
    for k, v in d.items():
        if isinstance(v, dict):
            flat(v, p + k + ".")
        else:
            print(p + k, v)


flat(json.loads(s))
