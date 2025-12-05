def puzzle1(data):
    invalid_total = 0
    for id_range in data:
        for num in id_range:
            s = str(num)
            midway = int(len(s)/2)
            if s[:midway] == s[midway:]:
                invalid_total += int(s)
    print("Puzzle 1:", invalid_total)



def puzzle2(data):
    pass


def parse_input(data):
    ranges = data.split(",")
    parsed_ranges = []
    for id_range in ranges:
        left, right = id_range.split("-")
        parsed_ranges.append(range(int(left), int(right)+1))
    return parsed_ranges



def main():
    with open("input/input_day02") as f:
        data = f.read()
    parsed_data = parse_input(data)
    puzzle1(parsed_data)
    puzzle2(parsed_data)


if __name__ == "__main__":
    main()
