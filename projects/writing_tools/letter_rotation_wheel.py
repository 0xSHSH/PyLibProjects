"""Letter rotation wheel • Example input: Python"""

import string

s = input().strip()

print(
    s.translate(
        str.maketrans(
            string.ascii_lowercase,
            string.ascii_lowercase[3:] + string.ascii_lowercase[:3],
        )
    )
)
