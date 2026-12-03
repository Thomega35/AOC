def solution(vals):
    # Implement the solution logic here
    number_of_occurences = {}
    for sublist in vals:
        for item in sublist:
            if item not in number_of_occurences:
                number_of_occurences[item] = 0
            number_of_occurences[item] += 1
    min_occurence1, min_occurence2, min_occurence3 = (0,0),(0,0),(0,0)
    for item, count in number_of_occurences.items():
        if count < min_occurence1[1] or min_occurence1 == (0,0):
            min_occurence3 = min_occurence2
            min_occurence2 = min_occurence1
            min_occurence1 = (int(item), count)
        elif count < min_occurence2[1] or min_occurence2 == (0,0):
            min_occurence3 = min_occurence2
            min_occurence2 = (int(item), count)
        elif count < min_occurence3[1] or min_occurence3 == (0,0):
            min_occurence3 = (int(item), count)
    return min_occurence1, min_occurence2, min_occurence3, min_occurence1[0] * min_occurence2[0] * min_occurence3[0]

if __name__ == "__main__" :
    vals = open('input.txt', 'r').read().splitlines()
    vals_parsed = [ i.split(',') for i in (vals)]
    print(solution(vals_parsed))
