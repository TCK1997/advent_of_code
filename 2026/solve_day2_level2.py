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
        waypoint_count = {}
        for waypoint in line.strip():
            if waypoint in waypoint_count:
                waypoint_count[waypoint] += 1
            else:
                waypoint_count[waypoint] = 1
        total = 0
        current_jump = "r"
        for next_biggest_waypoint in "rvbgyo":
            if next_biggest_waypoint not in waypoint_count:
                continue
            if waypoint_count[next_biggest_waypoint] == 0:
                continue
            if next_biggest_waypoint != current_jump:
                val = (waypoint_map[next_biggest_waypoint] - waypoint_map[current_jump])
                if val > 0:
                    total += val
                else:
                    total += 6 + val
                total += 6 * (waypoint_count[next_biggest_waypoint] - 1)
                current_jump = next_biggest_waypoint
            else:
                total += 6 * waypoint_count[next_biggest_waypoint]
        sol.append(total)
    return sol

with open("2026/day_2.sample", "r") as f:
    sample_sol = solve(f)
    print("sample:", sample_sol)

with open("2026/day_2.input", "r") as f:
    sol = solve(f)
    print("solution:", sol)