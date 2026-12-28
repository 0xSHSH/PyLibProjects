"""Path breadcrumb • Example input: /home/user/projects/demo"""

import pathlib

s = input().strip()

print(" › ".join(pathlib.PurePosixPath(s).parts))
