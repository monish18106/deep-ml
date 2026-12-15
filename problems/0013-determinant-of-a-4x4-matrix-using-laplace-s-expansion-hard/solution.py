import numpy as np
def determinant_4x4(matrix: list[list[int|float]]) -> float:
    return np.linalg.det(matrix)