"""
I got a hint from ChatGPT on part 1:
   
    "Hint: Instead of asking, "What is the shortest repeating sequence
    that reproduces this barcode?", ask yourself: If I assume the repeating sequence
    has length (k), how can I mathematically determine whether such a sequence is even 
    possible?"

"""

def is_size_valid(line: list[str] | str, instruct_size: int) -> bool:

    if isinstance(line, str):
        line = list(line)
    else:
        line = line.copy()

    remainder = instruct_size - (len(line) % instruct_size)
    line.extend(["?"] * remainder)

    for start_idx in range(instruct_size): # loop over each element

        chunk_items = set()

        for chunk_idx in range(start_idx, len(line), instruct_size): # loop over each chunk
            curr_item = line[chunk_idx]
            chunk_items.add(curr_item)

        if len(chunk_items) > 2:
            return False
        elif len(chunk_items) > 1 and "?" not in chunk_items:
            return False

    return True    

def get_largest_unique_group_count(line: list[str] | str) -> int:

    line = list(line)

    largest_unique_group = []
    temp_group = []

    for char in line:
        if char == "?":
            if len(largest_unique_group) < len(temp_group):
                largest_unique_group = temp_group.copy()
                temp_group = []
        else: 
            if char not in temp_group:
                temp_group.append(char)

    if not largest_unique_group:
        largest_unique_group = temp_group

    return len(largest_unique_group)


def part1(lines: list[list[str]]) -> int:
    lines = lines.copy()

    req_instruc_count = 0

    for line in lines:
        smallest_possible = get_largest_unique_group_count(line)
        
        if smallest_possible == 0:
            req_instruc_count += 1
            continue

        for instruct_size in range(smallest_possible, len(line) + 1):
        
            is_valid = is_size_valid(line, instruct_size)
            if is_valid:
                req_instruc_count += instruct_size
                break
        
    return req_instruc_count

def part2(lines: list[list[str]]) -> int:
    lines = lines.copy()

    barcode = ""
    for line in lines:
        line_str = "".join(line)
        barcode += line_str

    smallest_possible = get_largest_unique_group_count(barcode)
    
    for instruct_size in range(smallest_possible, len(barcode) + 1):
    
        is_valid = is_size_valid(barcode, instruct_size)
        if is_valid:
            return instruct_size

    return 0

def main():
    in_file = "input.txt"

    with open(in_file, "r") as file:
        lines = [
            list(line.rstrip("\n"))
            for line in file.readlines()
        ]
    

    req_instruc = part1(lines)
    print("Part one answer: ", req_instruc)

    req_instruc = part2(lines)
    print("Part two answer: ", req_instruc)

if __name__ == "__main__":
    main()