"""Quote typography fixer • Example input: He said "hello" again."""

import re

s = input().strip()

print(re.sub('"([^"]*)" ', r"“\1” ", s + " ").strip())
