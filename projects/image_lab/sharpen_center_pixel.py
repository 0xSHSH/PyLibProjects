"""Sharpen center pixel • Example input: 10 20 10/10 35 25/10 20 10"""

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
print(max(0, min(255, 5 * a[1][1] - sum([a[0][1], a[1][0], a[1][2], a[2][1]]))))
