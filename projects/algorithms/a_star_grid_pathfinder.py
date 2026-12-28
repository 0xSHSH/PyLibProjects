"""A star grid pathfinder • Example input: .... / .##. / ...# / ...."""

import heapq

s = input().strip()

grid = [r.strip() for r in s.split("/")]
if not all(grid) or grid[0][0] != "." or grid[-1][-1] != ".":
    raise ValueError("Start and goal must be open dots")
goal = (len(grid) - 1, len(grid[-1]) - 1)
q = [(0, 0, (0, 0), [])]
seen = set()
while q:
    _, d, p, path = heapq.heappop(q)
    if p in seen:
        continue
    seen.add(p)
    path = path + [p]
    if p == goal:
        print(path)
        break
    for i, j in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
        x, y = p[0] + i, p[1] + j
        if 0 <= x < len(grid) and 0 <= y < len(grid[x]) and grid[x][y] != "#":
            heapq.heappush(
                q, (d + 1 + abs(goal[0] - x) + abs(goal[1] - y), d + 1, (x, y), path)
            )
else:
    print("No path")
