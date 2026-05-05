import numpy as np


def noise_gate(x, threshold=0.01):
    x = np.asarray(x, dtype=np.float32)

    y = x.copy()

    y[np.abs(y) < threshold] = 0

    return y