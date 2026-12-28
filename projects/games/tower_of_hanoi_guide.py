"""Tower of Hanoi guide • Example input: 3"""

s = input().strip()
n = int(s)


def move(n, a, b, c):
    if n > 0:
        move(n - 1, a, c, b)
        print(a, "→", b)
        move(n - 1, c, b, a)


assert 1 <= n <= 10
move(n, "A", "C", "B")
