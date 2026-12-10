import re
import matplotlib.pyplot as plt


def get_coord(line: str) -> tuple[int, int]:
    assert is_coord(line)
    numbers = re.findall(r'\d+', line)
    return (int(numbers[0]), int(numbers[1]))

def get_shift(line: str) -> tuple[int, int]:
    assert is_relative_coord(line)

    left_split, right_split = line.split(",")

    x_string = left_split.split(" ")[-1]
    y_string = right_split.split(" ")[0]

    x_scaler = -1 if x_string[0] == "-" else 1
    y_scaler = -1 if  y_string[0] == "-" else 1

    shift = (
        int(x_scaler * int(x_string[1:])),
        int(y_scaler * int(y_string[1:]))
    )   
    return shift

def is_coord(line: str) -> bool:
    """Returns True if line is a coordinate for an ID."""
    if "is at" in line:
        return True
    else:
        return False

def is_relative_coord(line: str) -> bool:
    if "from" in line:
        return True
    else:
        return False

def is_between(line: str) -> bool:
    if "between" in line:
        return True
    else:
        return False

def get_coordinates(
    lines: list[str], 
    ids_to_line_idx: dict[str, int],
    id_val: str
) -> tuple[int, int]:

    line = lines[ids_to_line_idx[id_val]]

    if is_coord(line):
        coord = get_coord(line)
        return coord

    elif is_between(line):

        splits = line.split(" and ")
        left_id = splits[0].split(" ")[-1]
        right_id = splits[1].split(" ")[-1]

        l_coord = get_coordinates(
            lines,
            ids_to_line_idx,
            left_id
        )
        r_coord = get_coordinates(
            lines, 
            ids_to_line_idx, 
            right_id
        )
       
        coord = (
            int(min(l_coord[0], r_coord[0]) 
            + abs(l_coord[0] - r_coord[0]) / 2),
            int(min(l_coord[1], r_coord[1]) 
            + abs(l_coord[1] - r_coord[1]) / 2)
        )
        return coord
        
    elif is_relative_coord(line):
        
        rel_id = line.split(" from ")[1]
        rel_coord = get_coordinates(lines, ids_to_line_idx, rel_id)
        shift = get_shift(line)

        coord = (
            shift[0] + rel_coord[0],
            shift[1] + rel_coord[1]
        )
        return coord

def get_all_line_ids(line: str) -> list[str]:
    main_id = line.split(" ")[0]

    if is_coord(line):
        return [main_id]
    
    elif is_between(line):
        splits = line.split(" and ")
        left_id = splits[0].split(" ")[-1]
        right_id = splits[1].split(" ")[-1]
        return [main_id, left_id, right_id]
    
    elif is_relative_coord(line):
        rel_id = line.split(" from ")[1]
        return [main_id, rel_id]  

def get_valid_ids(lines: list[str]) -> list[str]:
    ids_to_line_idx: dict[str, int] = {}
    
    for i, line in enumerate(lines):
        id_val = line.split(" ")[0]
        ids_to_line_idx[id_val] = i

    valid_ids = set(ids_to_line_idx.keys()) 
    return list(valid_ids)

def remove_uneeded_information(lines: list[str]):
    ids_to_line_idx: dict[str, int] = {}

    for i, line in enumerate(lines):
        id_val = line.split(" ")[0]
        ids_to_line_idx[id_val] = i

    valid_ids = set(ids_to_line_idx.keys())

    valid_lines = []

    for line in lines:
        line_ids = get_all_line_ids(line)
        is_valid = True

        for line_id in line_ids:
            if line_id not in valid_ids:
                is_valid = False

        if is_valid:
            valid_lines.append(line)
                
    return valid_lines

def part1(
    lines: list[str], 
    start_id: str = "SHOVEL"
) -> tuple[int, int]:

    ids_to_line_idx: dict[str, int] = {}

    for i, line in enumerate(lines):
        id_val = line.split(" ")[0]
        ids_to_line_idx[id_val] = i

    final_coords = get_coordinates(lines, ids_to_line_idx, start_id)
    
    return final_coords

def part2(lines: list[str]) -> tuple[int, int]:
    ids_to_line_idx: dict[str, int] = {}
    
    for i, line in enumerate(lines):
        id_val = line.split(" ")[0]
        ids_to_line_idx[id_val] = i

    rel_id = "GQTPJ"
    rel_coord = get_coordinates(lines, ids_to_line_idx, rel_id)

    print(rel_coord)
    assert False
    shift = get_shift(lines[ids_to_line_idx[rel_id]])
    final_coords = (
        shift[0] + rel_coord[0],
        shift[1] + rel_coord[1]
    )

    return final_coords

def main():

    in_file = "test_input.txt"
    in_file = "input.txt"

    with open(in_file, "r") as file:
        lines = [
            line.rstrip("\n") 
            for line in file.readlines()
        ]

    lines = remove_uneeded_information(lines)

    coord = part1(lines)
    print(f"Part one result: {coord}")

    coord = part2(lines)
    print(f"Part two result: {coord}")

if __name__ == "__main__":
    main()