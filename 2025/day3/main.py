"""
Now, you need to make the largest joltage by turning on exactly twelve batteries within each bank.

The joltage output for the bank is still the number formed by the digits of the batteries you've turned on; 
the only difference is that now there will be 12 digits in each bank's joltage output instead of two.

Consider again the example from before:

987654321111111
811111111111119
234234234234278
818181911112111

Now, the joltages are much larger:

    In 987654321111111, the largest joltage can be found by turning on everything except some 1s at the end to produce 987654321111.
    In the digit sequence 811111111111119, the largest joltage can be found by turning on everything except some 1s, producing 811111111119.
    In 234234234234278, the largest joltage can be found by turning on everything except a 2 battery, a 3 battery, and another 2 battery near the start to produce 434234234278.
    In 818181911112111, the joltage 888911112111 is produced by turning on everything except some 1s near the front.

The total output joltage is now much larger: 987654321111 + 811111111119 + 434234234278 + 888911112111 = 3121910778619.
"""
from typing import Optional

f = open("test_data.txt", "r")
data = f.read().split("\n")


def find_max_voltage(bank_list: list, max_value: int) -> Optional[int]:
    index = bank_list.index(max_value)
    bank_list_starting_from_index = bank_list[index:]
    if len(bank_list_starting_from_index) == 1:
        return None
    else:
        next_max_value: str = max(bank_list_starting_from_index[1:])
        max_joltage: int = int(str(max_value) + str(next_max_value))
        return max_joltage

def solve_part1(data: list) -> int:
    total_output_joltage: int = 0
    for bank in data:
        bank_list: list = [int(x) for x in bank]
        initial_max_value: int = max(bank_list)
        modifier: int = 0

        max_voltage = None

        while max_voltage is None:
            max_voltage: Optional[int] = find_max_voltage(bank_list, initial_max_value - modifier)
            if not max_voltage:
                modifier += 1
            if modifier == 9:
                max_voltage = 0
        
        total_output_joltage += max_voltage

    return total_output_joltage





def test_solve_part1() -> None:
    f = open("test_data.txt", "r")
    data = f.read().split("\n")
    assert solve_part1(data) == 357, "Part 1 Solution Incorrect"


if __name__ == "__main__":
    test_solve_part1()
    part1_solution = solve_part1(data)
    print(f"Part 1 Solution: {part1_solution}\nPart 2 Solution: ")
    