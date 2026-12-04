with open("03.txt") as f:
    grid = f.read().splitlines()

coords = []
for y in range(len(grid)):
    for x in range(len(grid[0])):
        cell = grid[y][x]
        if cell == '#':
            coords.append((x, y))

from itertools import permutations
p1, p2 = 0, 0
for (x1, y1), (x2, y2) in permutations(coords, 2):
    dx, dy = x2-x1, y2-y1
    if (x1-dy, y1+dx) in coords and (x2-dy, y2+dx) in coords:
        p2 += 1
        if dx == 0 or dy == 0:
            p1 += 1

print("part 1:", p1//4)
print("part 2:", p2//4)
