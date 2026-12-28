"""Virtual piano frequencies • Example input: 60 64 67 72"""

s = input().strip()
a = list(map(int, s.split()))
for i in a:
    print(i, round(440 * 2 ** ((i - 69) / 12), 2), "Hz")
