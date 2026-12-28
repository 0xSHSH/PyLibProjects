"""Time zone shift by hours • Example input: 22 5"""

s = input().strip()
x, y = map(int, s.split())
print(f"Day offset {(x+y)//24}, hour {(x+y)%24}")
