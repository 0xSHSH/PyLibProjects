"""Chess knight destinations • Example input: d4"""

s = input().strip()

x = ord(s[0])
y = int(s[1])
print(
    [
        chr(i) + str(j)
        for i in range(97, 105)
        for j in range(1, 9)
        if abs((i - x) * (j - y)) == 2
    ]
)
