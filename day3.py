with open('input3.txt') as f:
    grid = [list(line) for line in f.read().splitlines()]


def print_grid():
    squareCounter = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] != '#':
                continue

            nextX = 1
            nextY = 1
            while True:
                try:
                    if grid[y+nextY][x] == '#' and grid[y+nextY][x+nextX] == '#' and grid[y][x+nextX] == '#':
                        squareCounter+=1
                    nextX+=1
                    nextY+=1
                except IndexError:
                    break
    print(squareCounter)


print_grid()