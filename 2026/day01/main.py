import math

def part1(id_counts: dict[int, int]) -> int:
    sorted_counters = dict(
        sorted(id_counts.items(), key=lambda item: item[1], reverse=True)
    )
    top_3 = list(sorted_counters.keys())[:3]
    return math.prod(top_3)

def part2(id_counts: dict[int, int]) -> int:
    sorted_counts = dict(
        sorted(id_counts.items(), key=lambda item: item[1])
    )
    bottom_3 = list(sorted_counts.keys())[:3]
    return math.prod(bottom_3)

def main():
    in_file = "input.txt"

    with open(in_file, "+r") as file:
        lines = [int(line.strip()) for line in file.readlines()]

    counts = {}
    for item_id in lines:
        is_counted = counts.get(item_id, None)
        if is_counted is not None:
            counts[item_id] += 1
        else:
            counts[item_id] = 1

    top_3_prod = part1(counts)
    bottom_3_prod = part2(counts)

    print(f"Part one answer: {top_3_prod}")
    print(f"Part two answer: {bottom_3_prod}")

if __name__ == "__main__":
    main()