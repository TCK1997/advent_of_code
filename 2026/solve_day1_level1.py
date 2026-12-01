def solve(f):
    common_id = {}
    for line in f:
        val = int(line)
        if val in common_id:
            common_id[val] += 1
        else:
            common_id[val] = 1
    top3 = sorted(common_id.items(), key = lambda x: x[1], reverse=True)[:3]
    return top3[0][0] * top3[1][0] * top3[2][0]

with open("day_1.sample", "r") as f:
    sample_sol = solve(f)
    print("sample:", sample_sol)

with open("day_1.input", "r") as f:
    sol = solve(f)
    print("solution:", sol)