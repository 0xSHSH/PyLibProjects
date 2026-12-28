"""Tiny sentiment lexicon • Example input: great good bad"""

s = input().strip()
w = s.split()
score = sum(
    (t in ["great", "good", "love"]) - (t in ["bad", "hate", "poor"]) for t in w
)
print(score, "positive" if score > 0 else "negative" if score < 0 else "neutral")
