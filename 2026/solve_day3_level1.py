def solve(f):
    grid = []
    for line in f:
        grid.append(list(line.strip()))
    grid_size = len(grid)
    for square_size in range(2, grid_size+1):
        


with open("day_3.sample", "r") as f:
    sample_sol = solve(f)
    print("sample:", sample_sol)

with open("day_3.input", "r") as f:
    sol = solve(f)
    print("solution:", sol)