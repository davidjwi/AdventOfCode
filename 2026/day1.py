def main() -> None:

    count_dict = {}
    with open("input.txt") as file:
        for line in file:
            number = int(line)
            if number not in count_dict:
                count_dict[number] = 1
            else:
                count_dict[number] += 1

    totals_for_each_number = []
    for key, val in count_dict.items():
        flipped = (val, key)
        totals_for_each_number.append(flipped)
    totals_for_each_number.sort()
    top_3_counts = totals_for_each_number[:3]  # [-3:] for highest counts

    answer = None
    for total_and_number in top_3_counts:
        if answer is None:
            answer = total_and_number[1]
        else:
            answer = answer * total_and_number[1]

    print(answer)


if __name__ == "__main__":
    main()
