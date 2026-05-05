import numpy as np


def pre_emphasis(x, alpha=0.97):
    x = np.asarray(x, dtype=np.float32)

    y = np.empty_like(x)

    y[0] = x[0]
    y[1:] = x[1:] - alpha * x[:-1]

    return y