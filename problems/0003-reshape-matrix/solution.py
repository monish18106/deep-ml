import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    arr = np.array(a)
    i,j = new_shape
    if arr.size != i*j:
        return []
    reshaped_matrix = arr.reshape(i,j)
    return reshaped_matrix