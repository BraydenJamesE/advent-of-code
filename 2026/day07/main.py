import re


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
        x_scaler * int(x_string[1:]),
        y_scaler * int(y_string[1:])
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

def parse_line(line: str):
    pass

def get_coordinates(
    lines: list[str], 
    ids_to_line_idx: dict[str, int],
    id_val: str
) -> tuple[int, int]:

    line = lines[ids_to_line_idx[id_val]]

    # if coord, get x and y and ID

    # if relative coord, get both IDs and shift

    # if between get all three IDs

    if is_coord(line):
        return get_coord(line)

    if is_relative_coord(line):
        pass

    if is_between(line):

        splits = line.split(" and ")
        left_id = splits[0].split(" ")[-1]
        right_id = splits[1].split(" ")[-1]

        
        print("left_right", left_id, right_id)

    


def part1(lines: list[str]) -> tuple[int, int]:

    ids_to_line_idx: dict[str, int] = {}

    for i, line in enumerate(lines):
        if "SHOVEL" in line:
            start_idx = i
        id_val = line.split(" ")[0]
        ids_to_line_idx[id_val] = i

    print(ids_to_line_idx)

    print(get_shift(lines[1]))
    print(get_coordinates(lines, ids_to_line_idx, "SHOVEL"))
    


    

    
    

    return None

def main():

    in_file = "input.txt"
    in_file = "test_input.txt"

    with open(in_file, "r") as file:
        lines = [
            line.rstrip("\n") 
            for line in file.readlines()
        ]

    coord = part1(lines)

    print(f"Part one result: {coord}")

if __name__ == "__main__":
    main()