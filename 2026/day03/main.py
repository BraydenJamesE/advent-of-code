
import numpy as np
import numpy.typing as npt

def rotate(matrix: npt.NDArray[np.number]) -> npt.NDArray[np.number]:
    """function rotates a matrix once."""
    assert False, "Function is incorrect"

    n = matrix.shape[0]
    rot_matrix = matrix.copy()

    i, j = 0, n-1
    while i != j:

        sub_matrix_flat = np.concatenate([
            rot_matrix[i, i:j].flatten(),
            rot_matrix[i:j, j].flatten(),
            np.flip(rot_matrix[j, i:j+1].flatten()),
            np.flip(rot_matrix[i+1:j, i].flatten()),
        ]).tolist()

        chunk_size = j-i + 1
        new_top = [sub_matrix_flat[-1]] + sub_matrix_flat[:chunk_size-1]
        new_right = sub_matrix_flat[chunk_size-2:2*chunk_size-2]
        new_bottom = np.flip(sub_matrix_flat[2*chunk_size-3:3*chunk_size-3]).tolist()
        new_left = np.flip(sub_matrix_flat[3*chunk_size-4:])

        rot_matrix[i, i:j+1] = new_top
        rot_matrix[i:j+1, j] = new_right
        rot_matrix[j, i:j+1] = new_bottom
        rot_matrix[i:j+1, i] = new_left

        i += 1
        j -= 1

    return rot_matrix

def part2(matrix: npt.NDArray[np.number]) -> npt.NDArray[np.number]:
    matrix = np.ones((7,7))
    
    n = matrix.shape[0]
    square_count = 0

    for rot in range(n - 2):
        # if rot != 0: 
        matrix = rotate(matrix)

        for row in range(n - 1):
            for col in range(n - 1):            
                if matrix[row, col] == 0:
                    continue

                sweep = 1
                while True:
                    sweep_row = row + sweep
                    sweep_col = col + sweep
                    if sweep_row >= n or sweep_col >= n:
                        break
                    
                    vals = (
                        matrix[row, sweep_col]
                        + matrix[sweep_row, col]
                        + matrix[sweep_row, sweep_col]
                    )
                    if vals == 3:
                        square_count += 1

                    sweep += 1

    return square_count

def part1(input_matrix: npt.NDArray[np.number]) -> int:
    
    n = input_matrix.shape[0]
    square_count = 0
    for row in range(n - 1):
        for col in range(n - 1):            
            if input_matrix[row, col] == 0:
                continue

            sweep = 1
            while True:
                sweep_row = row + sweep
                sweep_col = col + sweep
                if sweep_row >= n or sweep_col >= n:
                    break
                
                vals = (
                    input_matrix[row, sweep_col]
                    + input_matrix[sweep_row, col]
                    + input_matrix[sweep_row, sweep_col]
                )
                if vals == 3:
                    square_count += 1

                sweep += 1
    return square_count

def main():
    in_file = "input.txt"
    with open(in_file, "r") as file:
        lines = [line.rstrip("\n") for line in file.readlines()]

    n = len(lines)
    input_matrix = np.empty((n,n), dtype=int)
    for i in range(n):
        vec = [
            1 if char == "#" else 0
            for char in list(lines[i])
        ]
        input_matrix[i, :] = vec

    square_count = part1(input_matrix)
    print(f"Part one answer: {square_count}")

    rot_square_count = part2(input_matrix)
    print("Part two answer is not correct. I will return later")


if __name__ == "__main__":
    main()