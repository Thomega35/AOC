def solution(vals):
    # Implement the solution logic here
    count = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    count["r"] += vals.count("r")
    count["o"] += vals.count("o")
    count["y"] += vals.count("y")
    count["g"] += vals.count("g")
    count["b"] += vals.count("b")
    count["v"] += vals.count("v")

    res = count["r"] * len(count)
    pad = 0
    if count["v"] > 0:
        res += len(count) - 1 - pad
        res += (count["v"] - 1) * len(count)
    else:
        pad += 1
    if count["b"] > 0:
        res += len(count) - 1 - pad
        pad = 0
        res += (count["b"] - 1) * len(count)
    else:
        pad += 1
    if count["g"] > 0:
        res += len(count) - 1 - pad
        res += (count["g"] - 1) * len(count)
        pad = 0
    else:
        pad += 1
    if count["y"] > 0:
        res += len(count) - 1 - pad
        res += (count["y"] - 1) * len(count)
        pad = 0
    else:
        pad += 1
    if count["o"] > 0:
        res += len(count) - 1 - pad
        res += (count["o"] - 1) * len(count)
    return res


if __name__ == "__main__":
    vals_parsed = "vrvbvg"
    print(solution(vals_parsed))
    vals_parsed = "groovyyoyo"
    print(solution(vals_parsed))
    vals_parsed = "roygbvroygbvroygbv"
    print(solution(vals_parsed))
    vals_parsed = open('input.txt', 'r').read()
    print(solution(vals_parsed))
