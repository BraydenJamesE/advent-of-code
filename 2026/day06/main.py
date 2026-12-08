import numpy as np
import numpy.typing as npt
import networkx as nx

def get_neighbors(graph, idx: int) -> list[int]:
    """Returns list of neighbor indexes."""
    neighbors = np.where(graph[idx,:] == 1)[0]
    return neighbors.tolist()

def get_candidate_coords(coord):
    x, y = coord
    return {
        (x, y + 1),
        (x, y - 1),
        (x + 1, y),
        (x - 1, y)
    }

def get_shift_rule(
    old_coord: tuple[int, int],
    new_coord: tuple[int, int],
) -> tuple[int, int]:
    """Outputs a shift operation, i.e. move all down is (0, -1)."""

    shift = (
        new_coord[0] - old_coord[0], 
        new_coord[1] - old_coord[1]
    )
    
    return shift

def shift_coords(
    coord_map: dict[int, tuple[int, int]],
    shift: tuple[int, int],
    neg_scale_x: bool = False,
    neg_scale_y: bool = False
) -> dict[int, tuple[int, int]]:
    coord_map = coord_map.copy()
    x_scaler = -1 if neg_scale_x else 1
    y_scaler = -1 if neg_scale_y else 1

    for node_idx in coord_map.keys():
        cur_coords = coord_map[node_idx]
        coord_map[node_idx] = (
            x_scaler * cur_coords[0] + shift[0],
            y_scaler * cur_coords[1] + shift[1]
        )

    return coord_map

def build_coord_mapping(graph, mid_idx):

    coord_map: dict[int, tuple[int, int]] = {}
    coord_map[int(mid_idx)] = (0,0)

    vistited = {mid_idx}
    queue = [mid_idx]

    while queue:
        node = queue.pop(0) 
        # node_coord = coord_map[node]
        node_x = coord_map[node][0]
        node_y = coord_map[node][1]
        cand_coords = [
            (node_x, node_y + 1), # up
            (node_x, node_y - 1), # down
            (node_x + 1, node_y), # right
            (node_x - 1, node_y) # left
        ]
        for neighbor_idx in get_neighbors(graph, node):
            visited_parents = [
                parent for parent in get_neighbors(graph, neighbor_idx)
                if parent in vistited   
            ]

            if neighbor_idx not in vistited:
                vistited.add(int(neighbor_idx))
                queue.append(neighbor_idx)
                
                used_coords = list(coord_map.values())
                if len(visited_parents) == 1:
                    for cand_coord in cand_coords:
                        if cand_coord not in used_coords:
                            coord_map[neighbor_idx] = cand_coord
                            break
                elif len(visited_parents) == 2:
                    first_parent = visited_parents[0]
                    second_parent = visited_parents[1]

                    # ChatGPT helped me with this intersection logic.
                    first_coords = get_candidate_coords(coord_map[first_parent])
                    second_coords = get_candidate_coords(coord_map[second_parent])

                    intersection = first_coords & second_coords
                    available = intersection - set(coord_map.values())

                    assert len(available) == 1, available
                    new_coord = available.pop()
                    coord_map[neighbor_idx] = new_coord

                    coord_map[neighbor_idx] = new_coord
                                        
    return coord_map

def add_new_connection(
    graph: npt.NDArray[np.number], 
    edge: tuple[int, int]
) -> npt.NDArray[np.number]:
    s, t = edge
    graph[s,t] = 1
    return graph

def parse(line: list[str]) -> list[tuple[int,int]]:
    
    head, tails = line.split("-")
    head_node = int(head)

    parsed_output = []
    for tail in tails.split(","):
        tail_node = int(tail)
        edge = (head_node, tail_node)
        parsed_output.append(edge)

    return parsed_output

def get_min_node(lines: list[str]):
    min_node = np.inf
    for line in lines:
        out = np.array(parse(line))
        temp_min = np.min(out.flatten().tolist())
        if temp_min < min_node:
            min_node = temp_min
    return min_node

def build_graph(
    lines: list[str]
) -> tuple[npt.NDArray[npt.number], dict[int, int]]:

    edges = np.empty((2,0), dtype=int)
    for line in lines:
        out = parse(line)
        new_edges = np.array(out).T
        edges = np.append(edges, new_edges, axis=1)

    G = nx.from_edgelist(edges.T, create_using=nx.DiGraph)
    G = nx.to_undirected(G)
    nodes = list(G.nodes())
    idx_to_node = dict(enumerate(nodes))
    adj_dense = nx.to_numpy_array(G, nodelist=nodes)
    return adj_dense, idx_to_node

def part1(lines: list[str]) -> int:
    graph, idx_to_node = build_graph(lines)

    for _ in range(20):
        graph = graph @ graph
        graph /= graph.max()

    row_sums = graph.sum(axis=1)
    mid_grid_idx = np.argmax(row_sums)
    graph, _ = build_graph(lines)
    return idx_to_node[mid_grid_idx]

def part2(lines: list[str], mid_idx: int) -> tuple[int, int]:
    
    graph, idx_to_node = build_graph(lines)
    node_to_idx = {v: k for k,v in idx_to_node.items()}
    
    coord_map = build_coord_mapping(graph, node_to_idx[mid_idx])
   
    first_shift = get_shift_rule(
        coord_map[node_to_idx[1]],
        (47,30)
    )
    second_shift = get_shift_rule(
        coord_map[node_to_idx[2]],
        (29,59)
    )
    third_shift = get_shift_rule(
        coord_map[node_to_idx[3]],
        (56,35)
    )

    print("Part two print outs:")
    print("Simple shift rules")
    print(first_shift)
    print(second_shift)
    print(third_shift)

    print("Original coordinates")
    print(coord_map[node_to_idx[1]])
    print(coord_map[node_to_idx[2]])
    print(coord_map[node_to_idx[3]])

    print("New coords")
    print(47,30)
    print(29,59)
    print(56,35)

    # Looking at the print outs above, you can see the shift rule.
    coord_map = shift_coords(coord_map, [40, 46], neg_scale_y = True)
    return coord_map[node_to_idx[2026]]

def main():
    in_file = "test_input.txt"
    in_file = "input.txt"
    with open(in_file, "r") as file:
        lines = [
            line.rstrip("\n")
            for line in file.readlines()
        ]

    mid_idx = part1(lines)
    result = part2(lines, mid_idx)

    print()
    print(f"Part one results: {mid_idx}")
    print(f"Part two results: {result[0]},{result[1]}")


if __name__ == "__main__":
    main()