"""HTML entity escape • Example input: <strong>Tom & Jerry</strong>"""

import html

s = input().strip()

print(html.escape(s))
