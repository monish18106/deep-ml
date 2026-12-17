import numpy as np
def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> (np.ndarray, float, list[float]):
    
    weights = initial_weights.copy()
    bias = initial_bias
    mse_v = []

    for _ in range(epochs):

        z = np.dot(features,weights) + bias

        pred = 1 / (1+ np.exp(-z))

        mse = np.mean((pred - labels)**2)
        mse_v.append(mse)

        dz = 2 * (pred - labels) * pred * (1 - pred)

        dw = np.mean(dz[:, np.newaxis] * features , axis = 0)

        db = np.mean(dz)

        weights -= learning_rate * dw

        bias -= learning_rate * db

    return weights, bias, mse_v