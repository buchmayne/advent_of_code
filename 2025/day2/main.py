import math

f = open("input_data.txt", "r")
data = f.read().split(",")

def solve_part1(data: list) -> int:
    sum_total_invalid_ids: int = 0

    for id_range in data:
        id1, id2 = id_range.split("-")
        full_range = list(range(int(id1), int(id2) + 1))
        
        for id in full_range:
            if len(str(id)) % 2 == 0:
                idx = int(len(str(id)) / 2)
                
                pattern1 = str(id)[:idx]
                pattern2 = str(id)[idx:]
                
                if pattern1 == pattern2:
                    sum_total_invalid_ids += id

    return sum_total_invalid_ids

def solve_part2(data: list) -> int:
    list_invalid_ids: list = []

    for id_range in data:
        id1, id2 = id_range.split("-")
        full_range = list(range(int(id1), int(id2) + 1))
        
        for id in full_range:
            if len(set(str(id))) == 1:
                if len(str(id)) > 1:
                    list_invalid_ids.append(id)
            
            else:
                if len(str(id)) % 2 == 0:
                    idx = int(len(str(id)) / 2)
                    
                    pattern1 = str(id)[:idx]
                    pattern2 = str(id)[idx:]
                    
                    if pattern1 == pattern2:
                        list_invalid_ids.append(id)
                
                number_of_characters = len(str(id))
                half_characters_floored = math.floor(number_of_characters / 2)

                seq_to_check = list(range(1, half_characters_floored))

                for seq in seq_to_check:
                    pattern = str(id)[:seq]
                    splits = str(id).split(pattern)
                    if all(v == "" for v in splits):
                        list_invalid_ids.append(id)
                        break

    return sum(set(list_invalid_ids))


def test_part1() -> None:
    f = open("test_data.txt", "r")
    data = f.read().split(",")
    assert solve_part1(data) == 1227775554, "Incorrect Part 1 Solution"

def test_part2() -> None:
    f = open("test_data.txt", "r")
    data = f.read().split(",")
    assert solve_part2(data) == 4174379265, "Incorrect Part 2 Solution"


if __name__ == "__main__":
    test_part1()
    test_part2()
    part1_solution = solve_part1(data)
    part2_solution = solve_part2(data)
    print(f"Part 1: {part1_solution}\nPart 2: {part2_solution}")