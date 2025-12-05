def puzzle1(data):
    pass


def puzzle2(data):
    pass


def parse_input(data):
    return data.strip().split("\n")


def main():
    with open("input/input_day00") as f:
        data = f.read()
    parsed_data = parse_input(data)
    puzzle1(parsed_data)
    puzzle2(parsed_data)


if __name__ == "__main__":
    main()
