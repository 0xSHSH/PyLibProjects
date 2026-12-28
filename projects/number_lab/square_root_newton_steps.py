"""Square root Newton steps • Example input: 73"""

s = input().strip()
n = int(s)
x = 1
for i in range(9):
    x = (x + n / x) / 2
    print(round(x, 8))
