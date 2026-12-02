def part1(path: str, highest: bool) -> int:
    f = open(path, "r")

    # split lines creates a trailing entry that is blank
    data: list[int] = [int(x) for x in f.read().split("\n") if x]

    # iterate through each entry and create a hash map of the frequency the item occurs
    hashmap: dict = {}

    for x in data:
        if x in hashmap:
            hashmap[x] += 1
        else:
            hashmap[x] = 0

    three_highest_counts: list = sorted(
        [v for k, v in hashmap.items()], reverse=highest
    )[:3]
    three_most_freq_vals: list = []

    for k, v in hashmap.items():
        if v in three_highest_counts:
            if k not in three_most_freq_vals:
                three_most_freq_vals.append(k)

    result: int = 1
    for x in three_most_freq_vals:
        result *= x

    return result


if __name__ == "__main__":
    part1_test_result = part1("example.txt", highest=True)
    assert part1_test_result == 186276, (
        f"{part1_test_result} is not correct, should be 186276"
    )
    part2_test_result = part1("example.txt", highest=False)
    assert part2_test_result == 193050, (
        f"{part2_test_result} is not correct, should be 193050"
    )

    print(f"Part 1 Answer: {part1('input_text.txt', highest=True)}")
    print(f"Part 2 Answer: {part1('input_text.txt', highest=False)}")
