order = ['r','o','y','g','b','v']

def solution(vals):
    # Implement the solution logic here
    sum = 0
    pos = 0
    prev_pos = 0
    for i in range(len(vals)):
        while vals[i] != order[pos%len(order)]:
            pos = pos + 1
        sum += pos - prev_pos
        prev_pos = pos
        pos = pos + 1
    return sum

if __name__ == "__main__" :
    # vals_parsed = "obbvb"
    # vals_parsed = "vvvvvv"
    vals_parsed = open('input.txt', 'r').read()
    print(solution(vals_parsed))
