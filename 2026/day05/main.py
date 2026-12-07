
"""
ChatGPT helped me debug my sum accumulation in my recursive call for part1.
"""

def is_load(op: str) -> bool:
    return op[0] == "[" and op[2] == "]"

def oct_op(val: int) -> int:
    return int(oct(val)[2:])

def bksp_op(val: int) -> int:
    return val // 10

def div_op(val: int, A: int) -> int:
    return val // A

def rep_op(val: int, A: int, B: int) -> int:
    """Replaces all As with Bs in val."""
    return int(str(val).replace(str(A), str(B)))

def mult_op(val: int, A: int) -> int:
    return val * A

def append_op(val: int, A: int) -> int:
    return int(str(val) + str(A))

def parse(button: str, curr_val: int) -> int:
    if "oct" in button:
        return oct_op(curr_val)
    
    elif "bksp" in button:
        return bksp_op(curr_val)

    elif "*" in button: 
        A = int(button.split("*")[1][0])
        return mult_op(curr_val, A)

    elif "->" in button:
        splits = button.split("->")
        A = int(splits[0][-1])
        B = int(splits[1][0])
        return rep_op(curr_val, A, B)

    elif "/" in button:
        A = int(button.split("/")[1][0])
        return div_op(curr_val, A)

    else:
        A = int(button[1])
        return append_op(curr_val, A)

def part1(buttons):
    seen_vals = set()
    
    def dp(val: int, ops: list[str]) -> None:
        seen_vals.add(val)

        if len(ops) == 3:
            return None

        for op in buttons:
            new_op = ops + [op]
            new_val = parse(op, val)
            dp(new_val, new_op)

        return None

    dp(0, [])
    return sum(seen_vals)

def part2():
    pass

def main():
    in_file = "input.txt"

    with open(in_file, "r") as file:
        buttons = file.readline().rstrip("\n")
    buttons = buttons.split(" ")

    result = part1(buttons)
    print("Part one result: ", result)
    
    result = part1(buttons)
    print("Part one result: ", result)




if __name__ == "__main__":
    main()