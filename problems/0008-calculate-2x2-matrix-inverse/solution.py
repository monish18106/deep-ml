import numpy as np
def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    arr = np.array(matrix)
    det = np.linalg.det(arr)
    if det == 0:
        return None
    matrix = np.linalg.inv(arr)
    return matrix.tolist()