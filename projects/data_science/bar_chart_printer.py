"""Bar chart printer • Example input: 1 9 4 6 3"""

s = input().strip()
a = list(map(int, s.split()))
for x in a:
    print(f"{x:4}", "█" * round(x * 25 / max(a)))
