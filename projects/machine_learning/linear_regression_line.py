"""Linear regression line • Example input: 1 2 3 4/3 6 7 9"""

import statistics

s = input().strip()
a = [list(map(int, row.split())) for row in s.split("/")]
b, c = statistics.linear_regression(*a)
print(round(b, 3), round(c, 3))
