distance_to_travel = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}


def part1(input_path: str):
    f = open(input_path, "r")
    program: list[str] = [x for x in list(f.read()) if x != "\n"]
    distance_traveled: int = 0
    state = "r"
    for next_code in program:
        distance_traveled += distance_to_travel[state][next_code]
        state = next_code

    return distance_traveled


def part2(input_path: str):
    f = open(input_path, "r")
    program: list[str] = [x for x in list(f.read()) if x != "\n"]
    distance_traveled: int = 0
    state = "r"

    instruction_count = {}
    for next_code in program:
        if next_code in instruction_count:
            instruction_count[next_code] += 1
        else:
            instruction_count[next_code] = 1

    # need to finish part 2, find a way to determine the transition from state to next state

    return distance_traveled


if __name__ == "__main__":
    part1_answer = part1("input_data.txt")
    print(part1_answer)
