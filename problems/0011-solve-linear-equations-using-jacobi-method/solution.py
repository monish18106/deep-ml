import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    siz = len(A)
    x = [0.0]*siz

    for _ in range(n):
        new_x = [0.0] * siz

        for i in range(siz):
            s = 0

            for j in range(siz):
                if i != j:
                    s += A[i][j] * x[j]
                
            new_x[i] = (b[i] - s)/ A[i][i]
        
        x = new_x
    
    return [round(val,4) for val in x]