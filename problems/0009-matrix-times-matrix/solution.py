def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    if len(a[0]) != len(b):
        return -1
    c = []
    
    for i in range(len(a)):
        t = []

        for j in range(len(b[0])):
            k = 0

            for l in range(len(b)):
                k += a[i][l] * b[l][j]
            t.append(k)
        c.append(t[:])    

    return c