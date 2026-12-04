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
    return total


with open("day_3.sample", "r") as f:
    sample_sol = solve(f)
    print("sample:", sample_sol)

with open("day_3.input", "r") as f:
    sol = solve(f)
    print("solution:", sol)