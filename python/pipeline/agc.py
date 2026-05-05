import numpy as np


def agc(x, target_rms=0.2):
    x = np.asarray(x, dtype=np.float32)

    rms = np.sqrt(np.mean(x**2) + 1e-12)

    gain = target_rms / rms

    y = x * gain

    y = np.clip(
        y,
        -1.0,
        1.0
    )

    return y.astype(np.float32)