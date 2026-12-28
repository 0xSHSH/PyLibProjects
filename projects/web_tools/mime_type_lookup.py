"""MIME type lookup • Example input: diagram.svg"""

import pathlib

s = input().strip()

print(
    {
        ".svg": "image/svg+xml",
        ".json": "application/json",
        ".html": "text/html",
        ".png": "image/png",
    }.get(pathlib.Path(s).suffix.lower(), "application/octet-stream")
)
