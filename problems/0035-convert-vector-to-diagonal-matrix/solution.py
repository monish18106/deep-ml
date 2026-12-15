import numpy as np

def make_diagonal(x):
    n = len(x)
    a = [[0]*n for _ in range(n)]
    for i in range(n):
        a[i][i] = x[i]
        
    output = np.array(a)
    return np.array(output)