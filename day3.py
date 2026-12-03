with open('input3.txt') as f:
    grid = [list(line) for line in f.read().splitlines()]

def get_position(x, y):
    if 0 <= y < len(grid) and 0 <= x < len(grid[0]) and grid[y][x]:
        return grid[y][x]
    return '|'

def solve_part_one():
    squareCounter = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] != '#':
                continue

            nextX = 1
            nextY = 1
            while nextY < len(grid):
                if get_position(y+nextY, x) == '#' and get_position(y+nextY, x+nextX) == '#' and get_position(y,x+nextX) == '#':
                    squareCounter+=1
                nextX+=1
                nextY+=1
    print(squareCounter)

def solve_part_two():
    treeLocations = []
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] != '#':
                continue
            
            treeLocations.append((y, x))
           
    trees = set(treeLocations)
    squareCounter = 0
    for p in trees:
        for q in trees:
            if p == q:
                continue
            dx, dy = q[0] - p[0], q[1] - p[1]
            r = (q[0] - dy, q[1] + dx)
            s = (p[0] - dy, p[1] + dx)
            if r in trees and s in trees and p == min(p, q, r, s):
                squareCounter += 1

    print(squareCounter)

# solve_part_one()
solve_part_two()