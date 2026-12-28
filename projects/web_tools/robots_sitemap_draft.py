"""Robots sitemap draft • Example input: / /blog /about"""

import html

s = input().strip()
w = s.split()
print("<urlset>")
for path in w:
    print("<url><loc>https://example.org" + html.escape(path) + "</loc></url>")
print("</urlset>")
