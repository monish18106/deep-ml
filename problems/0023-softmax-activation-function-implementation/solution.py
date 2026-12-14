import math

def softmax(scores: list[float]) -> list[float]:
    ms = max(scores)

    ex_s = [math.exp(x - ms) for x in scores]

    ts = sum(ex_s)

    return [x / ts for x in ex_s]
