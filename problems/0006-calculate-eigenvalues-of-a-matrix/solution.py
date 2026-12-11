import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    ar = np.array(matrix)
    eigenvalues,b = np.linalg.eig(ar)
    return eigenvalues.tolist()