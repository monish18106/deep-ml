def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []
    if mode == "row":
        for i in matrix:
            a = sum(i)
            means.append(a/len(i))
    else:
        for i in range(len(matrix[0])):
            a = 0
            for j in range(len(matrix)):
                a += matrix[j][i]
            means.append(a/len(matrix))

    return means