"""Intent router • Example input: I need a refund"""

s = input().strip()

rules = {"billing": ["refund", "invoice"], "support": ["error", "broken"]}
print(
    next(
        (k for k, v in rules.items() if any(t in s.lower() for t in v)), "human review"
    )
)
