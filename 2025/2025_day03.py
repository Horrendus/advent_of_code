def puzzle1(data):
    joltage_sum = 0
    for row in data:
        high_value = max(row[:-1])
        high_index = row.index(high_value)
        low_value = max(row[high_index + 1:])
        joltage = high_value * 10 + low_value
        joltage_sum += joltage
    print("Puzzle 1:", joltage_sum)


def puzzle2(data):
    joltage_sum = 0
    for row in data:
        joltage_values = []
        high_index = -1
        for i in range(-11,1):
            if  i != 0:
                remaining_row = row[high_index + 1:i]
            else:
                remaining_row = row[high_index + 1:]
            value = max(remaining_row)
            high_index = remaining_row.index(value) + high_index + 1
            joltage_values.append(value)
        joltage = int("".join(map(str, joltage_values)))
        joltage_sum += joltage
    print("Puzzle 2: ", joltage_sum)


def parse_input(data):
    lines = data.strip().split("\n")
    return [[int(j) for j in line] for line in lines]


def main():
    with open("input/input_day03") as f:
        data = f.read()
    parsed_data = parse_input(data)
    puzzle1(parsed_data)
    puzzle2(parsed_data)


if __name__ == "__main__":
    main()
