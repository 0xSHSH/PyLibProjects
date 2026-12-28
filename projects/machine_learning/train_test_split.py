"""Train test split • Example input: A B C D E F G H"""

import random

s = input().strip()
w = s.split()
random.Random(7).shuffle(w)
i = int(0.75 * len(w))
print("Train", w[:i], "Test", w[i:])
