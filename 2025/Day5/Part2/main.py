def main():
    filepath = 'input'
    
    with open(filepath, 'r') as file:
        lines = file.readlines()
        idx_of_newline = lines.index('\n')

    answer = 0 
    fresh_id_tuples = []

    for id_range_idx in range(0, idx_of_newline):
        new_fresh_id = tuple(int(n) for n in lines[id_range_idx].split('-'))
        fresh_id_tuples.append(new_fresh_id)


    idx = 0
    iterations = 0
    while iterations < 2:
        if idx > len(fresh_id_tuples):
            iterations += 1
            idx = 0

        inner_idx = 0 
        while inner_idx < len(fresh_id_tuples) and idx < len(fresh_id_tuples):
            if inner_idx != idx:
                range1 = fresh_id_tuples[idx]
                range2 = fresh_id_tuples[inner_idx]
                if check_if_ranges_overlap(range1, range2):
                    new_range = merge_ranges(range1, range2)
                    fresh_id_tuples[idx] = new_range
                    fresh_id_tuples.remove(range2)
            inner_idx += 1

        idx += 1

    answer = calc_answer(fresh_id_tuples)

    print(answer)

def calc_answer(compressed_ranges: list):
    answer = 0
    for tup in compressed_ranges:
        num1, num2 = tup
        answer += num2 - num1 + 1
    return answer
        

def merge_ranges(id_range1: tuple, id_range2: tuple) -> tuple:
    new_range = list(id_range1 + id_range2)
    new_range.sort()
    new_range_start, new_range_stop = new_range[0], new_range[3]
    return (new_range_start, new_range_stop)


def check_if_ranges_overlap(id_range1: tuple, id_range2: tuple) -> bool:
    range1_start, range1_stop = id_range1
    range2_start, range2_stop = id_range2

    # XXX Adds 1 to make the range object inclusive
    range_range2 = range(range2_start, range2_stop + 1)

    if range1_start not in range_range2 and range1_stop not in range_range2:
        return False
    else:
        return True


if __name__ == '__main__':
    main()