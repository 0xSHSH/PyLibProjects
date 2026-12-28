"""Budget envelope allocator • Example input: 25000"""

s = input().strip()
a = list(map(int, s.split()))
print(
    {
        k: round(a[0] * v, 2)
        for k, v in zip(["needs", "wants", "savings"], [0.5, 0.3, 0.2])
    }
)
