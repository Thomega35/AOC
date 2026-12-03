
def solution(vals):
    square_count = 0
    # Implement the solution logic here
    for rows in range(len(vals)):
        for tl in range(len(vals)):
            if vals[rows][tl] == "#":
                for tr in range(tl + 1, len(vals)):
                    if rows + tr - tl < len(vals) and vals[rows][tr] == "#" and vals[rows + tr - tl][tl] == "#" and vals[rows + tr - tl][tr] == "#":
                                square_count += 1
    return square_count

if __name__ == "__main__" :
    test = "#####\n#####\n#####\n#####\n#####"
    vals_parsed = test.splitlines()
    print(solution(vals_parsed))
    test = "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#"
    vals_parsed = test.splitlines()
    print(solution(vals_parsed))
    vals_parsed = open('input.txt', 'r').read().splitlines()
    print(solution(vals_parsed))