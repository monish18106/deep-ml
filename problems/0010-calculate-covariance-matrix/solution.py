def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    n = len(vectors)
    m = len(vectors[0])

    means = [sum(v) / m for v in vectors]

    res = []

    for i in range(n):
        r = []

        for j in range(n):
            t = 0

            for k in range(m):
                t += (vectors[i][k] - means[i]) * (vectors[j][k] - means[j])

            cov = t / (m - 1)
            r.append(float(cov))

        res.append(r)

    return res