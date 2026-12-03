
def solution(vals):
    square_count = 0
    # Implement the solution logic here
    for rows in range(len(vals)):
        for tl in range(len(vals)):
            if vals[rows][tl] == "#":
                for next_row in range(len(vals)):
                    for tr in range(len(vals[next_row])):
                        if vals[next_row][tr] == "#":
                            #tr
                            row_delta = next_row - rows
                            col_delta = tr - tl
                            #bl
                            corner_row = rows - col_delta
                            corner_col = tl + row_delta
                            #br
                            opposite_row = next_row - col_delta
                            opposite_col = tr + row_delta
                            if (
                                (row_delta != 0 or col_delta != 0)
                                and 0 <= corner_row < len(vals)
                                and 0 <= corner_col < len(vals[corner_row])
                                and 0 <= opposite_row < len(vals)
                                and 0 <= opposite_col < len(vals[opposite_row])
                                and vals[corner_row][corner_col] == "#"
                                and vals[opposite_row][opposite_col] == "#"
                            ):
                                square_count += 1
    return square_count // 4

if __name__ == "__main__" :
    test = "#####\n#####\n#####\n#####\n#####"
    vals_parsed = test.splitlines()
    print(solution(vals_parsed))
    test = "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#"
    vals_parsed = test.splitlines()
    print(solution(vals_parsed))
    vals_parsed = open('input.txt', 'r').read().splitlines()
    print(solution(vals_parsed))