import matplotlib.pyplot as plt
import numpy as np
import numpy.typing as npt
import networkx as nx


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
    return idx_to_node[mid_grid_idx]

def main():
    in_file = "input.txt"
    in_file = "test_input.txt"
    with open(in_file, "r") as file:
        lines = [
            line.rstrip("\n")
            for line in file.readlines()
        ]

    result = part1(lines)
    print(f"Part one results: {result}")

    

if __name__ == "__main__":
    main()