def solve(f):
    grid = []
    for line in f:
        grid.append(list(line.strip()))
    grid_size = len(grid)
    total = 0
    for square_size in range(2, grid_size + 1):
        offset = square_size - 1
        for row in range(grid_size-offset):
            for col in range(grid_size-offset):
                if grid[row][col] == '#' and grid[row+offset][col] == '#' and grid[row][col+offset] == '#' and grid[row+offset][col+offset] == '#':
                    total += 1
                for x in range(1, square_size-1):
                    if grid[row+x][col] == '#' and grid[row+offset][col+x] == '#' and grid[row][col+offset-x] == '#' and grid[row+offset-x][col+offset] == '#':
                        total += 1
    return total


with open("day_3.sample", "r") as f:
    sample_sol = solve(f)
    print("sample:", sample_sol)

with open("day_3.input", "r") as f:
    sol = solve(f)
    print("solution:", sol)

"""
# #
# #
2x2 square cannot rotate

# . #
. . .
# . #

. # .
# . #
. # .
3x3 squre can rotate 1 square

# . . #
. . . .
. . . .
# . . #

. # . .
. . . #
# . . .
. . # .

. . # .
# . . .
. . . #
. # . .
4x4 square can rotate 2 square

assume x can vary between 1, (square_size-2) for square_size > 2.
top left translate to the right by x (row + x, col)
top right translate to the bottom by x (row, col + x)
bottom right translate to the right by -x (row - x, col)
bottom left translate to the bottom by -x (row, col - x)

so can just add another for loop to check for this rotation for square size > 2
"""