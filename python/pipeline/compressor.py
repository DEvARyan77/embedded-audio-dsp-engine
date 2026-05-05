import numpy as np


def compressor(
    x,
    threshold=0.25,
    ratio=4.0
):
    x = np.asarray(x, dtype=np.float32)

    mag = np.abs(x)

    over = mag > threshold

    gain = np.ones_like(x)

    gain[over] = (
        threshold +
        (mag[over] - threshold) / ratio
    ) / mag[over]

    y = x * gain

    return y.astype(np.float32)