WAYPOINT_PATTERN = "roygbv"
WAYPOINT_DICT = {
    "r": 0,
    "o": 1, 
    "y": 2, 
    "g": 3, 
    "b": 4, 
    "v": 5
}

def get_distance(curr_pos, wp) -> int:
    if WAYPOINT_DICT[curr_pos] >=  WAYPOINT_DICT[wp]:
        dist = (
            6 
            - WAYPOINT_DICT[curr_pos]
            + WAYPOINT_DICT[wp]
        )
    else:
        dist = WAYPOINT_DICT[wp] - WAYPOINT_DICT[curr_pos]
    return dist

def get_top_idx(arbitrary_list) -> int:

    top_idx = 0 
    for i, curr_pos in enumerate(arbitrary_list):
        top_val = arbitrary_list[top_idx]
        if top_val < curr_pos:
            top_idx = i
    return top_idx
        
def part1(rob_prog: str) -> int:
    curr_pos = "r"
    dist = 0
    for wp in list(rob_prog):
        dist += get_distance(curr_pos, wp)
        curr_pos = wp
    return dist

def part2(rob_prog: str) -> int:
    
    wp_counts: dict[str, int] = {}
    for wp in list(rob_prog):
        is_count = wp_counts.get(wp, None)
        if is_count is not None:
            wp_counts[wp] += 1
        else:
            wp_counts[wp] = 1

    curr_pos = "r"
    dist = 0
    remaining_wp = list(wp_counts.keys())
    while remaining_wp:

        all_dists = [
            get_distance(curr_pos, wp) 
            for wp in remaining_wp
        ]    

        top_dist_idx = get_top_idx(all_dists)
        farthest_wp = remaining_wp[top_dist_idx]

        dist += (
            all_dists[top_dist_idx]
            + (wp_counts[farthest_wp] - 1)
            * 6
        )
        remaining_wp.pop(top_dist_idx)
        curr_pos = farthest_wp
    return dist
    
def main():
    in_file = "input.txt"

    with open(in_file, "r") as file:
        rob_prog = file.read().rstrip("\n")

    dist1 = part1(rob_prog)
    dist2 = part2(rob_prog)

    print(f"Part one answer: {dist1}")
    print(f"Part two answer: {dist2}")

if __name__ == "__main__":
    main()