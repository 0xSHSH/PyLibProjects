"""Bullet list formatter • Example input: apples bananas cherries"""

s = input().strip()
w = s.split()
print("\n".join(f"{i}. {v}" for i, v in enumerate(w, 1)))
