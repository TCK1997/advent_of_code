def solve(f):
    waypoint_map = {
        "r" : 0,
        "o" : 1,
        "y" : 2,
        "g" : 3,
        "b" : 4,
        "v" : 5
    }
    sol = []
    for line in f:
        current = "r"
        total = 0
        for next_waypoint in line.strip():
            if current == next_waypoint:
                total += 6
            else:
                val = waypoint_map[next_waypoint] - waypoint_map[current]
                current = next_waypoint
                if val > 0:
                    total += val
                else:
                    total += 6 + val
        sol.append(total)
    return sol

with open("day_2.sample", "r") as f:
    sample_sol = solve(f)
    print("sample:", sample_sol)

with open("day_2.input", "r") as f:
    sol = solve(f)
    print("solution:", sol)