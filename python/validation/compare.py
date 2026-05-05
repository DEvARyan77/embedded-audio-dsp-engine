import numpy as np


def mse(a, b):
    a = np.asarray(a)
    b = np.asarray(b)

    return np.mean((a - b) ** 2)


def mae(a, b):
    a = np.asarray(a)
    b = np.asarray(b)

    return np.mean(np.abs(a - b))