import numpy as np


def fir_lowpass(x, taps=63):
    x = np.asarray(x, dtype=np.float32)

    fc = 0.12

    n = np.arange(taps) - (taps - 1) / 2

    h = 2 * fc * np.sinc(2 * fc * n)

    w = np.hamming(taps)

    h = h * w

    h /= np.sum(h)

    y = np.convolve(
        x,
        h,
        mode="same"
    )

    return y.astype(np.float32)