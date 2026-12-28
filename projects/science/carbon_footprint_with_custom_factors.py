"""Carbon footprint with custom factors • Example input: 50 0.18 100 0.7"""

s = input().strip()
a = list(map(float, s.split()))
km, travel, kwh, grid = a
print(round(km * travel + kwh * grid, 3), "kg CO2e")
