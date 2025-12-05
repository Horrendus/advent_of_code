def puzzle1(data):
    dial_position = 50
    dial_position_old = dial_position
    count_zero_positions = 0
    count_zero_during_rotation = 0
    for rotation in data:
        sign = 1
        if rotation[0] == "L":
            sign = -1
        print("Rotation: ", rotation)
        dial_position_old = dial_position
        dial_position += sign * rotation[1]
        while dial_position < 0 or dial_position > 99:
            print("Dial position between: ", dial_position)
            if dial_position < 0:
                dial_position = 100 - dial_position * -1
            if dial_position > 99:
                dial_position = 0 + (dial_position - 100)
            if not (dial_position == 0 or (dial_position_old == 0 and rotation[1] < 100)):
                count_zero_during_rotation += 1
        if dial_position == 0:
            count_zero_positions += 1
        print("Dial Position after: ", dial_position)
        print("Zero Postions: ", count_zero_positions)
        print("Zero Rotation: ", count_zero_during_rotation)
    print("Puzzle 1: ", count_zero_positions)
    print("Puzzle 2 (incorrect): ", count_zero_during_rotation + count_zero_positions)

def parse_input(data):
    lines = data.strip().split("\n")
    rotations = []
    for l in lines:
        rotation_direction = l[0]
        rotation_amount = int(l[1:])
        rotations.append((rotation_direction, rotation_amount))
    return rotations


def main():
    with open("input/input_day01_test.txt") as f:
        data = f.read()
    parsed_data = parse_input(data)
    puzzle1(parsed_data)


if __name__ == "__main__":
    main()
