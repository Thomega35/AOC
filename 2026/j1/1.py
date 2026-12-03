def solution(vals):
    # Implement the solution logic here
    number_of_occurences = {}
    for sublist in vals:
        for item in sublist:
            if item not in number_of_occurences:
                number_of_occurences[item] = 0
            number_of_occurences[item] += 1
    max_occurence1, max_occurence2, max_occurence3 = (0,0),(0,0),(0,0)
    for item, count in number_of_occurences.items():
        if count > max_occurence1[1]:
            max_occurence3 = max_occurence2
            max_occurence2 = max_occurence1
            max_occurence1 = (int(item), count)
        elif count > max_occurence2[1]:
            max_occurence3 = max_occurence2
            max_occurence2 = (int(item), count)
        elif count > max_occurence3[1]:
            max_occurence3 = (int(item), count)
    return max_occurence1, max_occurence2, max_occurence3, max_occurence1[0] * max_occurence2[0] * max_occurence3[0]

if __name__ == "__main__" :
    vals = open('input.txt', 'r').read().splitlines()
    vals_parsed = [ i.split(',') for i in (vals)]
    print(solution(vals_parsed))
